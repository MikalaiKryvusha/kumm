// Standalone playback, not linked to the game.
#ifdef _WIN32
#define NOMINMAX
#include <windows.h>
#include <psapi.h>
#pragma comment(lib,"psapi.lib")
#endif
#include "encounter.hpp"
#include <algorithm>
#include <chrono>
#include <fstream>
#include <iostream>
#include <set>
#include <sstream>
#include <cstdlib>
#include <new>

// Test executable only. One deterministic allocation refusal in the first
// unknown container insertion. No allocation hooks are linked to the game.
static bool refuseOne=false;
void* operator new(std::size_t n) {
    if (refuseOne) {
        refuseOne=false;
        throw std::bad_alloc();
    }
    if (auto* p=std::malloc(n?n:1)) return p;
    throw std::bad_alloc();
}
void operator delete(void* p) noexcept { std::free(p); }
void operator delete(void* p,std::size_t) noexcept { std::free(p); }

namespace {
using namespace komp;
void check(bool ok, const char* message) {
    if (!ok) throw std::runtime_error(message);
}
struct Fixture final : Provider {
    unsigned hero=15, reads=0, choices=0, recovers=0, attempts=0;
    std::vector<unsigned> dice{80};
    Roster roster;
    std::vector<std::pair<Ticket,Roster>> lost;
    UID origin=1, interrupt=0;
    bool missing=false, lose=false, delay=false, fail=false;
    EncounterManager* nested=nullptr;

    std::optional<unsigned> parent(Ticket t) override {
        ++reads;
        if (nested) {
            check(nested->resolve(t,Event::request,*this).status==Status::busy,"recursive request");
            check(!nested->retire(t) && nested->hasUnfinishedWork(),"recursive retirement");
        }
        if (missing) return {};
        return hero;
    }
    std::optional<Roster> select(Ticket t, unsigned level) override {
        ++choices;
        check(t.campaign==origin && level==hero,"provider identity");
        if (lose) {
            lost.emplace_back(t,roster);
            if (fail) throw std::runtime_error("answer lost");
            return {};
        }
        return roster;
    }
    std::optional<Roster> recover(Ticket t) override {
        ++recovers;
        if (delay) return {};
        for (const auto& saved:lost)
            if (saved.first==t) return saved.second;
        throw std::runtime_error("unknown recovery key");
    }
    std::optional<unsigned> face(UID campaign,UID uid) override {
        check(campaign==origin,"wrong campaign");
        ++attempts;
        if (interrupt==uid) { interrupt=0; return {}; }
        return dice[(uid-1)%dice.size()];
    }
};

struct Cost {
    using Clock=std::chrono::steady_clock;
    std::uint64_t total=0,worst=0,calls=0;
    Result measure(EncounterManager& manager,Ticket t,Event event,Provider& p) {
        const auto start=Clock::now();
        auto result=manager.resolve(t,event,p);
        const auto ns=std::chrono::duration_cast<std::chrono::nanoseconds>(Clock::now()-start).count();
        ++calls;
        total+=ns;
        worst=std::max(worst,static_cast<std::uint64_t>(ns));
        return result;
    }
    void show(const char* label) const {
        std::cout<<label<<" calls="<<calls<<" total_ns="<<total<<" worst_ns="<<worst<<'\n';
    }
};

void captured(const char* file) {
    std::ifstream input(file);
    check(input.good(),"missing points");
    EncounterManager manager(1,100);
    Fixture provider;
    std::set<UID> ids;
    std::set<FormID> seen;
    std::string line;
    unsigned pairs=0, twelve=0, mixed=0;
    std::uint64_t digest=14695981039346656037ull;
    while (std::getline(input,line)) {
        // FNV-1a of the normalized 236 fixture, independently extracted by
        // matching the point and the enclosing factory return sequence.
        if (!line.empty() && line.back()=='\r') line.pop_back();
        for (auto c:line) digest=(digest^static_cast<unsigned char>(c))*1099511628211ull;
        digest=(digest^10u)*1099511628211ull;
        std::istringstream read(line);
        FormID point,list,species;
        unsigned parent,selection;
        check(bool(read>>std::hex>>point>>list>>std::dec>>parent>>selection),"missing point fields");
        check(parent==15 && selection>=12 && selection<=15 && seen.insert(point).second,"wrong point");
        provider.hero=parent;
        provider.roster.clear();
        while (read>>std::hex>>species) provider.roster.push_back({species,1});
        check(read.eof() && !provider.roster.empty(),"missing member");
        if (selection==12) ++twelve;
        if (point>=0x37F4A && point<=0x37F56)
            check(selection==12 && list==(point==0x37F54?0x340B5u:0xA9F5Bu),"wrong cave list input");
        if (point==0x91E28) {
            check(list==0x3409C && selection==15 && provider.roster.size()==2 &&
                  provider.roster[0].species==0x84B19 && provider.roster[1].species==0x1E5F2,
                  "missing mixed pair");
            ++mixed;
        }
        Ticket t{1,point,list,1,Origin::list,true};
        auto result=manager.resolve(t,Event::request,provider);
        check(result.status==Status::ready && result.value && result.value->ticket==t,"capture rejected");
        const auto& d=*result.value;
        check(d.parent==parent && d.members.size()==provider.roster.size(),"wrong selection");
        if (d.members.size()==2) ++pairs;
        for (std::size_t n=0;n<d.members.size();++n) {
            const auto& a=d.members[n];
            check(ids.insert(a.uid).second && a.level==15 && a.face==80 &&
                  a.species==provider.roster[n].species,"wrong life");
        }
        provider.hero=300;
        check(manager.resolve(t,Event::consume,provider).value==result.value,"second read on consumption");
        check(manager.resolve(t,Event::request,provider).value==result.value,"second read on retry");
    }
    check(input.eof() && digest==0x590b7de42f81aa12ull,"wrong 236 fixture");
    for (FormID point=0x37F4A;point<=0x37F56;++point)
        check(seen.contains(point),"missing preselected point");
    check(seen.size()==24 && ids.size()==29 && pairs==5 && twelve==13 && mixed==1 && provider.reads==24 &&
          provider.choices==24 && provider.recovers==0 && provider.attempts==29,"capture totals");
    std::cout<<"PASS 24 points, 29 members, 5 pairs, 24 reads, 24 choices, 29 rolls\n";
}

void failures() {
    EncounterManager manager(1,8);
    Ticket t{1,1,2,1,Origin::list,true};
    Fixture p;
    p.nested=&manager;
    p.roster={{7,2},{8,1}};
    p.dice={0,1,99};
    p.hero=81;
    p.interrupt=2;
    for (auto bad : {Ticket{2,1,2,1,Origin::list,true}, Ticket{1,1,2,1,Origin::direct,false},
                     Ticket{1,0,2,1,Origin::list,true}, Ticket{1,1,2,0,Origin::list,true}})
        check(manager.resolve(bad,Event::request,p).status==Status::invalid,"invalid request");
    check(!p.reads && !manager.points() && !manager.lastUID(),"invalid request cost");
    p.missing=true;
    check(manager.resolve(t,Event::request,p).status==Status::pending && !p.choices,"parent failure");
    p.missing=false;
    auto unfinished=manager.resolve(t,Event::request,p);
    check(unfinished.status==Status::pending && !unfinished.value && manager.lastUID()==3 &&
          manager.hasUnfinishedWork() && !manager.retire(t),"interrupted face");
    check(manager.resolve(t,Event::consume,p).status==Status::reconcile,"partial consumption");
    auto other=t;
    other.point=2;
    p.hero=300;
    p.roster={{8,1}};
    auto neighbor=manager.resolve(other,Event::request,p);
    check(neighbor.value && neighbor.value->members[0].uid==4 && manager.hasUnfinishedWork(),"sibling");
    auto answer=manager.resolve(t,Event::request,p);
    check(answer.value && !manager.hasUnfinishedWork() && answer.value->parent==81,"retry");
    const auto& group=answer.value->members;
    check(group.size()==3 && group[0].level==1 && group[1].level==2 && group[2].level==101 &&
          group[0].species==7 && group[1].species==7 && group[2].species==8 &&
          group[0].uid==1 && group[1].uid==2 && group[2].uid==3,"wrong roster");
    check(p.attempts==5 && p.reads==3 && p.choices==2,"repeated effect");
    auto next=t;
    ++next.generation;
    check(manager.resolve(next,Event::repopulate,p).status==Status::stale,"early reset");
    check(manager.retire(t) && manager.retire(t),"repeated confirmation");
    check(manager.resolve(t,Event::request,p).status==Status::stale,"retired request");
    for (auto conflict : {Ticket{1,1,2,3,Origin::list,true},Ticket{1,1,3,2,Origin::list,true},
                          Ticket{1,1,2,2,Origin::direct,true},t}) {
        check(manager.resolve(conflict,Event::consume,p).status==Status::stale &&
              !manager.hasUnfinishedWork() && manager.lastUID()==4,"stale container replaced tombstone");
    }
    check(manager.resolve(next,Event::request,p).status==Status::stale,"unconfirmed generation");
    check(manager.resolve(next,Event::repopulate,p).status==Status::ready,"new generation");
    check(!manager.retire(t) && group[2].level==101 && manager.lastUID()==5,"stale retirement");
    next.source=8;
    check(manager.resolve(next,Event::request,p).status==Status::stale,"source changed");
    std::cout<<"PASS interrupted second member, changed parent, sibling, retirement, reentry\n";
}

void recovery() {
    for (bool fail : {false,true}) {
        EncounterManager manager(1,4);
        Fixture p;
        Ticket t{1,1,2,1,Origin::list,true};
        p.lose=true;
        p.fail=fail;
        try {
            auto result=manager.resolve(t,Event::request,p);
            check(!fail && result.status==Status::reconcile && !result.value,"uncertain selection");
        } catch (const std::runtime_error& ex) {
            check(fail && std::string(ex.what())=="answer lost","unexpected exception");
        }
        p.hero=100;
        p.delay=true;
        check(manager.hasUnfinishedWork() && manager.resolve(t,Event::request,p).status==Status::reconcile,"early retry");
        p.delay=false;
        auto result=manager.resolve(t,Event::request,p);
        check(result.value && result.value->parent==15 && result.value->members.empty(),"recovered empty");
        check(manager.resolve(t,Event::request,p).value==result.value && !manager.hasUnfinishedWork() &&
              p.reads==1 && p.choices==1 && p.recovers==2 && !p.attempts && !manager.lastUID(),"lost response");
    }
    EncounterManager m(1,8);
    Fixture provider;
    provider.lose=true;
    Ticket a{1,1,2,1,Origin::list,true};
    Ticket b{1,2,2,1,Origin::list,true};
    provider.roster={{7,2}};
    check(m.resolve(a,Event::request,provider).status==Status::reconcile,"missing A");
    provider.roster={{8,1}};
    check(m.resolve(b,Event::request,provider).status==Status::reconcile,"missing B");
    provider.roster.clear();
    provider.hero=300;
    auto answerB=m.resolve(b,Event::request,provider).value;
    check(answerB && answerB->members.size()==1 && answerB->members[0].species==8 &&
          m.hasUnfinishedWork(),"wrong recovery B");
    auto answerA=m.resolve(a,Event::request,provider).value;
    check(answerA && answerA->members.size()==2 && answerA->members[0].species==7 &&
          answerA->members[1].species==7 && answerA->parent==15 &&
          provider.reads==2 && provider.choices==2 && provider.recovers==2 &&
          provider.attempts==3 && !m.hasUnfinishedWork(),"wrong recovery A");
    std::cout<<"PASS keyed recovery for empty and two interleaved nonempty outcomes\n";
}

void orphanAndDirect() {
    Ticket t{1,1,2,1,Origin::list,true};
    Fixture p;
    EncounterManager interrupted(1,8);
    refuseOne=true;
    try {
        interrupted.resolve(t,Event::consume,p);
    } catch (const std::bad_alloc&) {
        check(!refuseOne && interrupted.points()==0,"unrelated allocation failure");
    }
    check(!refuseOne && !interrupted.points() && interrupted.hasUnfinishedWork() &&
          interrupted.resolve(t,Event::request,p).status==Status::reconcile &&
          !p.reads && !p.choices && !p.attempts,"orphan lost on allocation failure");
    EncounterManager orphan(1,8);
    for (auto event : {Event::consume, Event::request, Event::consume, Event::repopulate}) {
        auto denied=orphan.resolve(t,event,p);
        check(denied.status==Status::reconcile && !denied.value && orphan.hasUnfinishedWork() &&
              !orphan.retire(t) && !p.reads && !p.choices && !p.recovers && !p.attempts &&
              !orphan.lastUID(),"orphan redrawn");
    }
    EncounterManager direct(1,8);
    std::set<UID> ids;
    for (FormID point=0x65060; point<=0x65064; ++point) {
        Ticket rat{1,point,0x25314,1,Origin::direct,true};
        auto d=direct.resolve(rat,Event::request,p).value;
        check(d && d->ticket==rat && d->members.size()==1 && d->members[0].species==0x25314 &&
              ids.insert(d->members[0].uid).second && direct.resolve(rat,Event::request,p).value==d,
              "direct rat");
    }
    check(p.reads==5 && p.attempts==5 && !p.choices && !p.recovers,"direct controls");
    Fixture group;
    EncounterManager same(1,8);
    group.roster={{7,3}};
    group.interrupt=2;
    group.dice={1,80,99};
    auto partial=same.resolve(t,Event::request,group);
    check(!partial.value && partial.status==Status::pending && same.lastUID()==3 &&
          same.hasUnfinishedWork(),"partial group");
    group.hero=300;
    group.dice[0]=99;
    auto complete=same.resolve(t,Event::request,group).value;
    check(complete && complete->members.size()==3 && complete->parent==15 && !same.hasUnfinishedWork() &&
          group.attempts==4 && group.choices==1 && group.reads==1,"same group repeated");
    for (unsigned n=0;n<3;++n) {
        const auto& member=complete->members[n];
        check(member.uid==n+1 && member.species==7 &&
              member.level==(n==0?1u:n==1?15u:19u),"wrong member");
    }
    std::cout<<"PASS orphan quarantine, 5 direct rats, interrupted same-species triple\n";
}

void limits() {
    for (unsigned hero : {15u,300u,26478u,26479u}) {
        EncounterManager manager(2,8);
        Ticket t{2,1,2,1,Origin::direct,true};
        Fixture p;
        p.origin=2;
        p.hero=hero;
        p.dice={99};
        auto result=manager.resolve(t,Event::request,p);
        if (hero==26479) {
            p.hero=1;
            check(!result.value && result.status==Status::overflow && manager.hasUnfinishedWork() &&
                  manager.resolve(t,Event::request,p).status==Status::overflow,"overflow");
        } else {
            const unsigned expected=hero==15?19:hero==300?372:32767;
            check(result.value && result.value->members.size()==1 &&
                  result.value->members[0].level==expected,"direct level");
        }
        check(!p.choices && p.reads==1 && p.attempts==1,"direct call counts");
    }
    Ticket t{1,1,2,1,Origin::list,true};
    for (auto roster : {Roster{{1,0}},Roster{{0,1}},Roster{{1,4},{2,5}},Roster{{1,65535}}}) {
        EncounterManager manager(1,8);
        Fixture p;
        p.roster=roster;
        auto first=manager.resolve(t,Event::request,p);
        auto again=manager.resolve(t,Event::request,p);
        check(!first.value && !again.value && manager.hasUnfinishedWork() && p.choices==1 &&
              !manager.lastUID() && !p.attempts,"invalid roster");
    }
    EncounterManager full(1,8,std::numeric_limits<UID>::max()-1);
    Fixture p;
    p.roster={{1,2}};
    check(full.resolve(t,Event::request,p).status==Status::overflow && !p.attempts,"UID exhaustion");
    EncounterManager bad(1,8);
    p.dice={0,100};
    auto result=bad.resolve(t,Event::request,p);
    check(result.status==Status::invalid && !result.value && bad.hasUnfinishedWork() &&
          bad.resolve(t,Event::request,p).status==Status::invalid && p.attempts==2,"invalid face");
    std::cout<<"PASS bounds, direct placements, overflow, capacity, malformed rows and face\n";
}

void costs() {
    EncounterManager manager(1,8);
    Ticket t{1,1,2,1,Origin::list,true};
    Fixture p;
    p.roster={{1,3}};
    Cost fresh,repeat,refusal;
    std::weak_ptr<const Decision> old;
    for (unsigned i=1;i<=10000;++i) {
        check(old.expired(),"retained retired decision");
        t.generation=i;
        auto current=fresh.measure(manager,t,i==1?Event::request:Event::repopulate,p);
        check(current.value && current.value->members.size()==3,"fresh");
        old=current.value;
        check(repeat.measure(manager,t,Event::consume,p).value==current.value,"repeat");
        check(manager.retire(t) && refusal.measure(manager,t,Event::request,p).status==Status::stale,"retired");
    }
    check(manager.points()==1 && manager.lastUID()==30000 && old.expired() && p.reads==10000 &&
          p.choices==10000 && p.attempts==30000,"unbounded history");
    fresh.show("fresh");
    repeat.show("repeat");
    refusal.show("retired");
    std::cout<<"points="<<manager.points()<<" retained_decisions=0 bytes_per_member="<<sizeof(Member)<<'\n';
}

#ifdef _WIN32
std::uint64_t privateBytes() {
    PROCESS_MEMORY_COUNTERS_EX data{};
    check(GetProcessMemoryInfo(GetCurrentProcess(),reinterpret_cast<PROCESS_MEMORY_COUNTERS*>(&data),
                               sizeof(data))!=0,"process memory");
    return data.PrivateUsage;
}

void manyPoints() {
    EncounterManager m(1,8);
    Fixture provider;
    provider.roster={{7,3}};
    Cost fresh,refused;
    Ticket t{1,1,2,1,Origin::list,true};
    const auto before=privateBytes();
    for (t.point=1;t.point<=10000;++t.point)
        check(fresh.measure(m,t,Event::request,provider).status==Status::ready,"map growth");
    const auto live=privateBytes();
    for (t.point=1;t.point<=10000;++t.point) check(m.retire(t),"retirement");
    const auto retired=privateBytes();
    provider.roster.assign(1024,Row{7,1});
    for (t.point=10001;t.point<=20000;++t.point) {
        check(refused.measure(m,t,Event::request,provider).status==Status::capacity,"capacity");
        check(m.resolve(t,Event::request,provider).status==Status::capacity,"terminal retry");
    }
    const auto final=privateBytes();
    check(m.points()==20000 && m.lastUID()==30000 && provider.choices==20000,"capacity retry effects");
    check(final < retired + 10000ull*1024*sizeof(Row),"retained rejected rosters");
    fresh.show("distinct");
    refused.show("oversize");
    std::cout<<"process private bytes baseline/live/retired/after refusals "
             <<before<<" "<<live<<" "<<retired<<" "<<final<<'\n';
}
#endif
}

int main(int argc,char** argv) {
    try {
        check(argc==2,"expected points.txt");
        captured(argv[1]);
        failures();
        recovery();
        orphanAndDirect();
        limits();
        costs();
#ifdef _WIN32
        manyPoints();
#endif
    } catch (const std::exception& e) {
        std::cerr<<e.what()<<'\n';
        return 1;
    }
}
