// Isolated test of the actual request manager and four compiled profiles.
#include "mob_init.hpp"
struct Captured {
    komp::FormID point, source;
    unsigned parent;
    std::vector<komp::Member> members;
};
#include "profiles.inc"
#include <chrono>
#include <iostream>
#include <map>
#include <type_traits>
using namespace komp;
using namespace komp::birth;
namespace {
constexpr FormID rat=0x25314, wolf=0x6E912, timber=0x1E5F6, imp=0x1E649;
constexpr Ticket direct{1,0x65060,rat,1,Origin::direct,true};
constexpr Ticket pack{1,0x37F4A,0xA9F5B,1,Origin::list,true};
void check(bool ok, const char* message) {
    if (!ok) throw std::runtime_error(message);
}

struct Source : Provider, Choices {
    unsigned level=15, die=32, reads=0, selects=0, faces=0, picks=0;
    Roster roster{{rat,2},{timber,1}};
    std::vector<unsigned> results{85,0,75,0};
    UID lose=0;
    std::size_t interrupted=0;
    bool raise=false, alternate=false;
    Population* population=nullptr;
    std::map<std::pair<UID,std::size_t>,std::pair<unsigned,unsigned>> history;

    std::optional<unsigned> parent(Ticket) override { ++reads; return level; }
    std::optional<Roster> select(Ticket,unsigned) override { ++selects; return roster; }
    std::optional<Roster> recover(Ticket) override { throw std::runtime_error("reselection"); }
    std::optional<unsigned> face(UID,UID uid) override { ++faces; return alternate?(uid%2?80u:99u):die; }
    std::optional<unsigned> pick(UID campaign,UID uid,std::size_t index,unsigned bound) override {
        check(campaign==1 && bound,"choice identity");
        if (population) {
            check(population->prepare(pack,Event::request,*this,*this).status==Status::busy,"recursive");
            check(!population->retire(pack),"premature retirement");
        }
        ++picks;
        auto [it,inserted]=history.try_emplace({uid,index},bound,results.at(index));
        check(it->second.first==bound,"changed bound");
        if (lose==uid && index==interrupted && inserted) {
            if (raise) throw std::bad_alloc();
            return {};
        }
        return it->second.second;
    }
};

void ratCase() {
    Population p(1,8);
    Source s;
    auto b=p.prepare(direct,Event::request,s,s);
    check(b.status==Status::ready && b.value->size()==1,"direct");
    const auto& m=b.value->front();
    static_assert(std::is_const_v<std::remove_reference_t<decltype(b.value->front())>>);
    check(m.ticket==direct && m.ordinal==0 && m.life.uid==1 && m.life.level==6 &&
          m.parent==15 && m.life.face==32 && m.life.species==rat,"rat identity");
    check(m.maximum.health==12 && m.current.health==12 && m.current.magicka==0 &&
          m.current.fatigue==105 && m.combat==30 && m.magic==60 && m.stealth==30 &&
          m.attack==7 && m.traits.soul==1 && m.armor==0 && !m.frostResistance,"rat stats");
    check(m.traits.style==0x2F47E && m.traits.script==0x5D000800 && m.traits.packages.size()==2 &&
          m.traits.packages[1].radius==1500 && m.traits.factions.size()==5 &&
          m.traits.attributes==std::array<unsigned,8>{20,15,1,20,9,20,10,20} &&
          m.traits.behavior[0]==100,"rat behavior");
    check(m.inventory.size()==3 && m.inventory[0].id==0x3368F && m.inventory[1].id==15 &&
          m.inventory[1].count==2 && m.inventory[2].id==0x5000083C && m.equipment.empty() &&
          m.death.empty() && m.spells.size()==1 && m.spells[0].id==35697 &&
          m.spells[0].effects.at(0).magnitude==5 && m.abilities.empty(),"rat contents");
    check(s.reads==1 && !s.selects && s.faces==1 && s.picks==4,"rat costs");
    check(p.retire(direct),"retire");
    auto next=direct;
    ++next.generation;
    s.results={84,74};
    auto a=p.prepare(next,Event::repopulate,s,s);
    check(a.status==Status::ready && a.value->at(0).life.uid==2 &&
          a.value->at(0).inventory.size()==2 && a.value->at(0).spells.empty() &&
          m.inventory.size()==3 && m.life.uid==1,"chance boundaries and old handle");
    check(p.prepare(direct,Event::request,s,s).status==Status::stale,"old generation");
}

void interruption() {
    for (unsigned i=0;i<4;i++) for (bool error : {false,true}) {
        Population p(1,8);
        Source s;
        s.lose=2; s.interrupted=i; s.raise=error; s.population=&p;
        try {
            auto attempt=p.prepare(pack,Event::request,s,s);
            check(!error && attempt.status==Status::pending && !attempt.value,"partial group");
        } catch (const std::bad_alloc&) {
            check(error,"unexpected allocation failure");
        }
        check(!p.retire(pack),"retired unfinished");
        check(p.prepare(pack,Event::consume,s,s).status==Status::pending && s.picks==5+i,"partial consume");
        s.level=300; s.die=99;
        Source other;
        check(p.prepare(direct,Event::request,other,other).value->at(0).life.uid==4,"interleaving");
        auto retry=p.prepare(pack,Event::request,s,s);
        check(retry.status==Status::ready && retry.value->size()==3,"resume");
        const auto& g=*retry.value;
        check(g[0].life.uid==1 && g[1].life.uid==2 && g[2].life.uid==3 && g[1].ordinal==1 &&
              g[1].parent==15 && g[0].life.level==6 && g[1].life.level==6 &&
              g[2].life.species==timber && g[2].maximum.health==81 &&
              g[2].frostResistance==20 && g[2].abilities.size()==1,"mixed group");
        check(p.prepare(pack,Event::consume,s,s).value==retry.value &&
              p.prepare(pack,Event::request,s,s).value==retry.value &&
              s.reads==1 && s.selects==1 && s.faces==3 && s.picks==s.history.size()+1,
              "repeated work");
    }
}

void bounds() {
    for (unsigned level : {1u,9u,37u,124u,125u,255u,256u,372u,32767u}) {
        Population p(1,8);
        Source s;
        s.level=level; s.die=80; s.roster={{wolf,1},{imp,1}}; s.results={0,0};
        auto out=p.prepare(pack,Event::request,s,s);
        check(out.status==Status::ready,"level refused");
        const auto& w=out.value->at(0);
        const auto& a=out.value->at(1);
        check(w.life.level==level && w.maximum.health==8*level+12 &&
              w.combat==25+2*level && w.frostResistance==20 &&
              a.magic==60+2*level && a.maximum.magicka==20*level &&
              a.abilities.at(0).code==0x41574157 && a.spells.at(0).id==0xA97F3,"wide levels");
    }
    Population p(1,8);
    Source s;
    auto t=pack;
    t.eligible=false;
    check(p.prepare(t,Event::request,s,s).status==Status::invalid && !s.reads,"protected");
    s.roster={{rat,1},{0x9AD8,1}};
    check(p.prepare(pack,Event::request,s,s).status==Status::invalid && !s.picks,"unsupported");
    const auto refused=p.prepare(pack,Event::consume,s,s);
    check(refused.status==Status::invalid && !refused.value &&
          p.prepare(pack,Event::request,s,s).status==Status::invalid &&
          !s.picks && s.reads==1 && s.selects==1 && s.faces==2,"unsupported consume");
    ++t.point; t.eligible=true;
    s.roster={};
    check(p.prepare(t,Event::request,s,s).value->empty(),"empty");
    s.results={100};
    check(p.prepare(direct,Event::request,s,s).status==Status::invalid,"invalid draw");
    check(p.prepare(direct,Event::consume,s,s).status==Status::invalid,"invalid consume");
    check(p.prepare(direct,Event::request,s,s).status==Status::invalid && s.picks==1,"invalid retry");
    ++t.point;
    s.level=26479; s.die=99; s.roster={{imp,1}};
    check(p.prepare(t,Event::request,s,s).status==Status::overflow && s.picks==1,"level overflow");
}

void nested() {
    Population p(1,8);
    Source s;
    s.die=48;
    s.results={85,11,75,3,74};
    s.lose=1; s.interrupted=3;
    const auto lost=p.prepare(direct,Event::request,s,s);
    check(lost.status==Status::pending && !lost.value && s.picks==4,"nested failure");
    s.results={0,0,0,0,74};
    auto b=p.prepare(direct,Event::request,s,s);
    check(b.status==Status::ready && b.value->size()==1 && s.picks==6,"nested resume");
    auto& m=b.value->at(0);
    check(m.life.level==9 && m.inventory.size()==3 && m.inventory[1].id==88972 &&
          m.inventory[1].capacity==4 && !m.inventory[1].soul && m.spells.empty(),"nested gem");
}

void ringLoot() {
    Population p(1,8);
    Source s;
    s.die=48;
    s.results={85,9,75,0,74};
    s.lose=1; s.interrupted=4;
    auto lost=p.prepare(direct,Event::request,s,s);
    check(lost.status==Status::pending && !lost.value,"pending ring");
    s.results={0,0,0,1,74};
    auto retry=p.prepare(direct,Event::request,s,s);
    check(retry.status==Status::ready && s.picks==6,"ring retry");
    const auto& m=retry.value->at(0);
    auto ring=m.inventory.at(1);
    check(m.equipment.empty() && ring.id==0x38011 && ring.script==0x70006419 &&
          !m.inventory.at(0).script && !compiledProfiles().items.at(15).script,"ring ownership");
    unsigned scripts=0;
    for (auto& [id,leaf] : compiledProfiles().items) {
        if (leaf.type==0x544F4C43 && !leaf.enchantment) { // unenchanted CLOT
            check(leaf.script==0x70006419u+(id-0x38011u),"wrong script link");
            ++scripts;
        } else if (leaf.type!=0x544F4C43 && leaf.type!=0x4B4F4F42)
            check(!leaf.script,"spurious script");
    }
    check(scripts==22 && compiledProfiles().items.size()==457,"ring coverage");
}

void undead() {
    const auto& data=compiledProfiles();
    unsigned alchemy=0;
    for (auto& [id,leaf] : data.items) {
        if (leaf.type==0x48434C41) {
            check(leaf.id==id && leaf.effects.size()==1,"potion effect");
            ++alchemy;
        }
    }
    check(alchemy==59 && data.items.at(0x33685).effects.size()==4,"alchemy coverage");
    for (auto [level,minimum,span] : std::array<std::array<unsigned,3>,8>{{
            {1,1,9},{4,1,9},{5,10,2},{9,10,2},{10,12,2},{11,12,2},{12,14,2},{32767,14,2}}}) {
        for (auto species : {0x2AAC3u,0x25E4Cu}) {
            Population p(1,8);
            Source s;
            s.level=level; s.die=80;
            s.results={0,75,span-1,0,0,0};
            s.lose=1; s.interrupted=2;
            const Ticket t{1,1,species,1,Origin::direct,true};
            auto first=p.prepare(t,Event::request,s,s);
            check(first.status==Status::pending && !first.value && s.picks==3,"tier interrupted");
            s.level=2; s.results[2]=0;
            auto retry=p.prepare(t,Event::request,s,s);
            check(retry.status==Status::ready && s.reads==1 && s.picks==7,"tier recovery");
            auto& m=retry.value->at(0);
            check(m.inventory.size()==2 && m.inventory[1].id==15 &&
                  m.inventory[1].count==minimum+span-1 && s.history.at({1,2}).first==span,
                  "highest tier selection");
            check(m.abilities.size()==6 && m.diseaseResistance==100 && m.poisonResistance==100 &&
                  m.magicResistance==30 && m.frostResistance==30 && m.fireWeakness==60 &&
                  m.waterBreathing && !m.waterWalking,"undead effects");
            if (species==0x2AAC3u) check(!m.current.fatigue,"zero fatigue");
        }
    }
    Source s;
    Population p(1,8);
    s.results={0,74,0,0,0};
    s.roster={{0x25E4C,2}};
    auto b=p.prepare(pack,Event::request,s,s);
    check(b.status==Status::ready && b.value->size()==2 &&
          b.value->at(0).life.uid!=b.value->at(1).life.uid &&
          b.value->at(0).inventory.size()==1 && b.value->at(1).inventory.size()==1,"empty tier");
}

void equipment() {
    auto one=[](FormID id,unsigned level,std::vector<unsigned> draws) {
        Population p(1,8);
        Source s;
        s.die=80; s.level=level; s.results=std::move(draws);
        Ticket t{1,1,id,1,Origin::direct,true};
        auto out=p.prepare(t,Event::request,s,s);
        check(out.status==Status::ready && out.value->size()==1,"equipment request");
        return out.value->front();
    };
    auto m=one(0x9D6D,12,{0,5});
    check(m.equipment==std::vector<std::size_t>{0} && m.inventory.at(0).id==0x35DD5 &&
          m.inventory.at(0).durability==400 && m.inventory.at(1).id==0x33568 &&
          m.spells.at(0).kind==3 && m.spells.at(0).effects.size()==2,"single gear");
    auto low=one(0x1E5F2,2,{0,0,0,0,0,0});
    check(low.equipment==std::vector<std::size_t>{1} && low.armor==0,"before shield");
    auto guard=one(0x1E5F2,3,{0,0,0,0,0,0,0});
    check(guard.equipment==std::vector<std::size_t>{1,2} && guard.inventory.at(1).id==0x229BB &&
          guard.inventory.at(2).id==0x23923 && guard.inventory.at(2).durability==375 &&
          guard.armor==1350 && guard.spells.at(1).script==0xC768B &&
          guard.paralysisResistance==100 && guard.frostResistance==70,"guard kit");
    auto ring=one(0x1E5F4,15,{0,0,98,0,0,0,0,0});
    check(ring.inventory.at(2).id==0x91AAE && ring.inventory[2].enchantment==0x47801 &&
          ring.inventory[2].script==0x70006466 && ring.equipment==std::vector<std::size_t>{1} &&
          ring.spells.at(1).script==0xC768C,"enchanted loot");
    auto scroll=one(0x5D2BC,15,{0,0,0,90,0,0});
    auto tome=one(0x5D2BC,15,{0,0,0,90,0,27,0,0});
    check(scroll.inventory.at(2).id==0x849F4 && scroll.inventory[2].enchantment==0x5B031 &&
          !scroll.inventory[2].script && tome.inventory.at(2).id==0x7002294 &&
          tome.inventory[2].script==0x7001CA0 && !tome.inventory[2].enchantment &&
          tome.equipment.empty() && tome.waterWalking && tome.normalWeaponsResistance==100,"books");
    const auto& enchanted=compiledProfiles().items.at(0x3D7DB);
    check(enchanted.enchantment==0x38348 && enchanted.charge==600 &&
          enchanted.durability==70,"initial condition");
    Population p(1,8);
    Source s;
    s.roster={{0x24DDB,2}};
    s.results={0,0,0,0,0,0,75,0};
    s.lose=2; s.interrupted=7;
    check(p.prepare(pack,Event::request,s,s).status==Status::pending,"kit interruption");
    s.results[7]=1;
    auto retry=p.prepare(pack,Event::request,s,s);
    check(retry.status==Status::ready && retry.value->at(1).inventory.at(2).id==0x25056 &&
          s.picks==17,"kit recovery");
    Source conflict;
    conflict.roster={{0x1E5F4,1}};
    conflict.results={0,0,0,99,0,0,0,0};
    auto t=pack; ++t.point;
    auto failed=p.prepare(t,Event::request,conflict,conflict);
    auto before=conflict.picks;
    check(!failed.value && failed.status==Status::invalid && before==8 &&
          p.prepare(t,Event::request,conflict,conflict).status==Status::invalid &&
          before==conflict.picks,"ambiguous gear rerolled");
}

void playback() {
    Population p(1,64);
    Source s;
    s.results.assign(16,0);
    s.alternate=true;
    std::size_t ready=0;
    for (auto& row : points) {
        Ticket t{1,row.point,row.source,1,Origin::list,true};
        s.roster.clear();
        s.level=row.parent;
        for (auto m : row.members) {
            s.roster.push_back({m.species,1});
        }
        auto out=p.prepare(t,Event::request,s,s);
        check(out.status==Status::ready && out.value->size()==row.members.size(),"roster");
        for (auto& mob : *out.value) {
            auto m=row.members.at(mob.ordinal);
            check(mob.ticket==t && mob.parent==row.parent && mob.life.uid==m.uid &&
                  mob.life.species==m.species && mob.life.face==m.face && mob.life.level==m.level &&
                  !(mob.traits.flags & 128),"personal decision");
            if (m.species==imp) {
                check(mob.maximum.health==(m.level==15?99u:123u) &&
                      mob.maximum.magicka==(m.level==15?300u:380u),"imp resources");
            } else if (m.species==0x25E55) {
                check(mob.diseaseResistance==100 && mob.poisonResistance==100 &&
                      mob.frostResistance==30 && mob.magicResistance==30 &&
                      mob.fireWeakness==60 && mob.waterBreathing &&
                      mob.maximum.health==(m.level==15?118u:147u),"zombie profile");
            }
            ++ready;
        }
        check(p.prepare(t,Event::consume,s,s).value==out.value,"unstable decision");
    }
    check(ready==29 && s.faces==29 && s.reads==24 && s.selects==24,"capture coverage");
    std::cout << "240: 24 points, 29 prepared members with controlled item draws\n";
}

void measure(const char* label, Roster participants, unsigned draws) {
    using Clock=std::chrono::steady_clock;
    Population p(1,8);
    Source s;
    s.results.assign(16,0);
    s.roster=std::move(participants);
    auto t=pack;
    for (int repeat=0;repeat<2;++repeat) {
        long long worst=0, total=0;
        for (int i=0;i<10000;++i) {
            auto start=Clock::now();
            auto out=p.prepare(t,repeat?Event::consume:(i?Event::repopulate:Event::request),s,s);
            auto duration=std::chrono::duration_cast<std::chrono::nanoseconds>(Clock::now()-start).count();
            worst=std::max<long long>(worst,duration);
            total+=duration;
            check(out.status==Status::ready && out.value->size()==3,"timing");
            if (!repeat && i!=9999) {
                check(p.retire(t),"retirement");
                ++t.generation;
                s.history.clear();
            }
        }
        std::cout << label << (repeat?" consume":" prepare")
                  << " x10000 sum ns " << total << " worst ns " << worst << '\n';
    }
    check(s.reads==10000 && s.faces==30000 && s.picks==10000*draws,"timed counts");
}
}
int main() try {
    equipment();
    undead();
    ringLoot();
    nested();
    ratCase();
    interruption();
    bounds();
    playback();
    measure("animals",{{rat,2},{timber,1}},6);
    measure("undead",{{0x25E55,1},{0x25E4C,1},{0x2AAC3,1}},13);
    measure("equipment",{{0x9D6D,1},{0x1E5F2,1},{0x5D2BC,1}},13);
    std::cout << "PASS isolated MobInit, 8 interrupted groups, 9 level boundaries\n";
} catch (const std::exception& e) {
    std::cerr << "FAIL " << e.what() << '\n';
    return 1;
}
