// Offline only. Roster fixtures are separate from compiledProfiles().
#include "mob_init.hpp"
#include "catalogue.inc"
#include <iostream>
#include <map>
#include <set>
#include <chrono>

using namespace komp;
using namespace komp::birth;
struct Capture { UID campaign; FormID point, source; Roster members; };
#include "captures.inc"

namespace {
#ifdef KOMP_SCHOOLS
constexpr unsigned profileCount=47;
#else
constexpr unsigned profileCount=42;
#endif
void require(bool ok,const char* why) {
    if (!ok) throw std::runtime_error(why);
}
struct Inputs : Provider, Choices {
    Roster current;
    std::vector<unsigned> overrideDraws;
    bool alternate=false;
    unsigned hero=15, reads=0, selects=0, faces=0, picks=0;
    std::optional<unsigned> parent(Ticket) override { ++reads; return hero; }
    std::optional<Roster> select(Ticket,unsigned) override { ++selects; return current; }
    std::optional<Roster> recover(Ticket) override { throw std::logic_error("unexpected lost response"); }
    std::optional<unsigned> face(UID,UID id) override { ++faces; return alternate && id%2==0?99u:80u; }
    std::optional<unsigned> pick(UID,UID,std::size_t index,unsigned n) override {
        require(n>0,"empty draw");
        ++picks;
        return overrideDraws.empty()?0:overrideDraws.at(index);
    }
};

void direct() {
    const auto& profiles=compiledProfiles().profiles;
    require(profiles.size()==profileCount,"profile coverage");
    std::set<FormID> seen;
    using Clock=std::chrono::steady_clock;
    long long total=0,worst=0;
    for (auto level : {1u,2u,3u,15u,19u,124u,125u,255u,256u,372u,32767u}) {
        Population p(1,64);
        Inputs s;
        s.hero=level;
        for (auto& [id,profile] : profiles) {
            Ticket request{1,id,id,1,Origin::direct,true};
            auto start=Clock::now();
            auto result=p.prepare(request,Event::request,s,s);
            auto duration=std::chrono::duration_cast<std::chrono::nanoseconds>(Clock::now()-start).count();
            worst=std::max<long long>(worst,duration);
            total+=duration;
            if (result.status!=Status::ready)
                std::cerr << "refusal: species " << std::hex << id << std::dec << " L" << level << '\n';
            require(result.status==Status::ready && result.value->size()==1,"direct");
            const auto& m=result.value->front();
            require(m.life.level==level && m.life.species==id && m.maximum.health>0 &&
                    m.current.health==m.maximum.health && m.traits.style==profile.traits.style &&
                    !(m.traits.flags&128) && !m.traits.packages.empty(),"incomplete input");
            if (id==0x1E5EA && level==15)
                require(m.maximum.health==20 && m.maximum.magicka==50 && m.maximum.fatigue==108 &&
                        m.combat==99 && m.spells.at(0).kind==2,"fixed champion");
            if (id==0x1E5F3)
                require(m.spells.size()==6 && m.spells[0].id==0xF1A && m.spells[1].id==0x512B &&
                        m.spells[2].id==0x5118,"all-spell source");
            if (id==0x2DBC) require(m.restoreHealth==2 && (level!=15 || m.maximum.health==88),"troll");
            if (id==0xC20D) require(m.poisonWeakness==25,"ogre");
            if (id==0x1E64B) require(m.shockResistance==30,"spriggan");
            if (id==0x9D6C && level==15) require(m.maximum.health==132,"new minotaur");
            require(p.prepare(request,Event::consume,s,s).value==result.value,"duplicate");
            seen.insert(id);
        }
        require(s.reads==profileCount && s.faces==profileCount && !s.selects,"direct calls");
    }
    require(seen.size()==profileCount && seen.contains(0x2DBC) && seen.contains(0x1E5EA),"untested role");
    std::cout << profileCount*11 << " direct calls, total ns " << total << " worst ns " << worst << '\n';
}

void competition() {
    Population p(1,8);
    Inputs s;
    const Ticket ticket{1,1,0x1E5F4,1,Origin::direct,true};
    s.overrideDraws={0,0,0,99,0,0,0,0};
    auto refused=p.prepare(ticket,Event::request,s,s);
    require(refused.status==Status::invalid && !refused.value && s.picks==8,"gear conflict");
    s.overrideDraws.clear();
    for (auto event : {Event::consume,Event::request}) {
        auto retry=p.prepare(ticket,event,s,s);
        require(retry.status==Status::invalid && !retry.value && s.picks==8 &&
                s.reads==1 && s.faces==1,"gear conflict rerolled");
    }
    require(!p.retire(ticket),"retired refused group");
    std::cout << "ambiguous gear rejected, no redrawing on consume or request\n";
}

void playback() {
#ifdef KOMP_SCHOOLS
    const std::set<FormID> unavailable{0x9AD8,0x1E779,0x84B1B};
#else
    const std::set<FormID> unavailable{0x9AD8,0x1E779,0x84B1B,0x9F957,0x411AF};
#endif
    for (UID campaign : {239,240,251}) {
        Population p(campaign,64);
        Inputs s;
        s.alternate=true;
        unsigned ready=0,refused=0,uid=0;
        for (auto& c: captures) {
            if (c.campaign!=campaign) continue;
            Ticket ticket{campaign,c.point,c.source,1,Origin::list,true};
            s.current=c.members;
            bool unsupported=false;
            std::vector<FormID> expected;
            for (auto row:s.current) {
                unsupported |= unavailable.contains(row.species);
                for (unsigned j=0;j<row.count;++j) expected.push_back(row.species);
            }
            auto before=s.picks;
            auto out=p.prepare(ticket,Event::request,s,s);
            auto after=s.picks;
            auto repeat=p.prepare(ticket,Event::consume,s,s);
            require(repeat.status==out.status && repeat.value==out.value && after==s.picks,"unstable data");
            if (unsupported) {
                require(out.status==Status::invalid && !out.value && s.picks==before,"unsupported group");
                refused+=static_cast<unsigned>(expected.size());
                uid+=static_cast<unsigned>(expected.size());
            } else {
                require(out.status==Status::ready && out.value->size()==expected.size(),"missing roster");
                for (auto& m:*out.value) {
                    ++uid;
                    require(m.ticket==ticket && m.life.uid==uid && m.life.species==expected.at(m.ordinal)
                        && m.life.level==(uid%2?15u:19u),"wrong decision");
                    ++ready;
                }
            }
        }
        require(s.reads==24 && s.selects==24 && s.faces==uid,"fixture calls");
        std::cout << campaign << " prepared " << ready << " refused " << refused << '\n';
#ifdef KOMP_SCHOOLS
        require(campaign==239?(ready==24 && refused==4):(ready==29 && !refused),"expanded replay");
#else
        require(campaign==239?(ready==23 && refused==5):
                campaign==240?(ready==29 && !refused):(ready==28 && refused==1),"replay coverage");
#endif
    }
}
#ifdef KOMP_SCHOOLS
struct School : Inputs {
    bool lose=true;
    unsigned bound=0, choice=0;
    std::optional<unsigned> pick(UID campaign,UID uid,std::size_t index,unsigned n) override {
        require(campaign==1 && uid==1,"life");
        ++picks;
        if (index!=6) return 0;
        if (lose) {
            lose=false;
            bound=n;
            return {};
        }
        require(n==bound,"tier changed");
        return choice;
    }
};

void schools() {
    for (unsigned level : {12u,13u,32767u}) {
        for (auto last : {false,true}) {
            Population p(1,8);
            School s;
            s.hero=level;
            s.choice=last?(level==12?3u:2u):0u;
            auto t=Ticket{1,1,0x411AF,1,Origin::direct,true};
            const auto incomplete=p.prepare(t,Event::request,s,s);
            require(incomplete.status==Status::pending && !incomplete.value && s.picks==7,"interrupted spell");
            s.hero=2;
            auto result=p.prepare(t,Event::request,s,s);
            require(result.status==Status::ready && result.value->size()==1,"school preparation");
            const auto& m=result.value->front();
            const auto id=level==12?(last?0x3C3EBu:0x3C3E9u):(last?0x3C3EEu:0x3C3ECu);
            require(m.magic==50+2*level && s.bound==(level==12?4u:3u) &&
                    m.spells.at(0).id==id && m.spells.at(1).script==0xB9922 &&
                    m.traits.script==0x43CA8 && m.chameleon==10 && m.equipment.empty(),"school result");
            require(p.prepare(t,Event::consume,s,s).value==result.value && s.picks==8 &&
                    s.reads==1 && s.faces==1,"retry calls");
        }
    }
    std::cout << "school thresholds: 74, 76 and 65584, both edges recovered\n";
}
#endif
}
int main() try {
#ifdef KOMP_SCHOOLS
    schools();
#endif
    competition();
    direct();
    playback();
} catch (const std::exception& e) {
    std::cerr << "FAIL " << e.what() << '\n';
    return 1;
}
