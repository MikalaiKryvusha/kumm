// Plan 140: pass the actual immutable 263 catalogue decisions across the
// constructor boundary. No game installation, native plugin or save writes.
#include "birth_handoff.hpp"
#include "catalogue.inc"
#include <chrono>
#include <cstdlib>
#include <iostream>
#include <map>
#include <string_view>

// Standalone executable only. Fail the exact allocation that precedes
// delivery, rather than relying on a particular implementation of vector.
namespace fault {
    std::size_t count{}, fail{};
}
void* operator new(std::size_t n) {
    if (++fault::count==fault::fail) throw std::bad_alloc();
    if (void* p=std::malloc(n ? n : 1)) return p;
    throw std::bad_alloc();
}
void operator delete(void* p) noexcept { std::free(p); }
void operator delete(void* p,std::size_t) noexcept { std::free(p); }

using namespace komp;
using namespace komp::birth;
#ifndef KOMP_RELEASE_BASE
struct Capture { UID campaign; FormID point, source; Roster members; };
#include "captures.inc"
#endif

namespace {
constexpr FormID wolf=0x6E912, archer=0x84B1A;
constexpr Ticket ticket{50,9,47,1,Origin::list,true};
void check(bool value, const char* message) {
    if (!value) throw std::runtime_error(message);
}
struct Inputs final : Provider, Choices {
    Roster roster{{wolf,2},{archer,1}};
    unsigned hero=40, reads{}, rolls{}, picks{}, selections{};
    std::optional<unsigned> parent(Ticket) override { ++reads; return hero; }
    std::optional<Roster> select(Ticket,unsigned) override { ++selections; return roster; }
    std::optional<Roster> recover(Ticket) override { throw std::logic_error("selection lost"); }
    std::optional<unsigned> face(UID,UID id) override {
        ++rolls;
        if (hero==40 && id<=2) return id==1 ? 18u : 74u;
        return hero==300 && id%2==0 ? 99u : 80u;
    }
    std::optional<unsigned> pick(UID,UID,std::size_t,unsigned n) override {
        check(n>0,"empty draw");
        ++picks;
        return 0;
    }
};

enum class Mode { accept, reject, lost, interrupted, wrong, wrongLife, collide };
struct Stand final : Factory {
    BirthHandoff* manager{};
    Mode mode{};
    unsigned creates{}, lookups{};
    Attempt last{};
    FormID foreign{};
    Receipt create(Attempt key,const MobInit& m,const NumericInit& n) override {
        ++creates;
        check(key.campaign==m.ticket.campaign && key.life==m.life.uid && key.number &&
              m.life.level==unsigned(n.level),"input identity");
        if (manager) {
            check(manager->deliver(m.ticket,m.ordinal).status==Status::busy,"reentry");
            check(!manager->retire(m.ticket),"retire during callback");
        }
        last=key;
        if (mode==Mode::lost) return {key,Outcome::unknown,0};
        if (mode==Mode::interrupted) throw std::runtime_error("lost acknowledgement");
        if (mode==Mode::reject) return {key,Outcome::absent,0};
        if (mode==Mode::collide) return {key,Outcome::present,foreign};
        return {key,Outcome::present,FormID(100+key.life)};
    }
    Receipt recover(Attempt key) override {
        ++lookups;
        check(last==key,"wrong attempt");
        if (mode==Mode::wrong) return {{key.campaign+1,key.life,key.number},Outcome::present,9};
        if (mode==Mode::wrongLife) return {{key.campaign,key.life+1,key.number},Outcome::present,9};
        if (mode==Mode::lost) return {key,Outcome::unknown,0};
        if (mode==Mode::reject) return {key,Outcome::absent,0};
        return {key,Outcome::present,FormID(100+key.life)};
    }
};

void interrupted() {
    Stand f;
    BirthHandoff h(50,5,f);
    f.manager=&h;
    Inputs in;
    auto b=h.prepare(ticket,Event::request,in,in);
    check(b.status==Status::ready && b.value->size()==3 && !h.complete(ticket),"group");
    const auto& g=*b.value;
    check(g[0].life.level==9 && g[1].life.level==37 &&
          g[0].maximum.health==84 && g[1].maximum.health==308 &&
          g[2].equipment.size()==2,"prepared stats and equipment");
    const auto picks=in.picks;
    check(h.deliver(ticket,3).status==Status::invalid && !f.creates,"ordinal");
    auto first=h.deliver(ticket,0);
    check(first.status==Status::ready && first.form==101,"first");
    f.mode=Mode::reject;
    check(h.deliver(ticket,1).status==Status::pending && !h.retire(ticket),"safe refusal");
    const auto partial=h.prepare(ticket,Event::consume,in,in);
    check(partial.status==Status::pending && !partial.value && f.creates==2 && !f.lookups,
          "consume incomplete group");
    const Attempt rejected=f.last;
    f.mode=Mode::accept;
    check(h.deliver(ticket,2).form==103 && !h.complete(ticket),"third");
    f.mode=Mode::interrupted;
    try { h.deliver(ticket,1); throw std::logic_error("no exception"); }
    catch (const std::runtime_error& x) { check(std::string_view(x.what())=="lost acknowledgement","exception"); }
    check(f.last.life==rejected.life && f.last.number==rejected.number+1,"new attempt");
    f.mode=Mode::wrong;
    check(h.deliver(ticket,1).status==Status::reconcile,"foreign campaign");
    f.mode=Mode::wrongLife;
    check(h.deliver(ticket,1).status==Status::reconcile && !h.complete(ticket) &&
          f.creates==4 && !h.prepare(ticket,Event::consume,in,in).value,"foreign life");
    f.mode=Mode::lost;
    check(h.deliver(ticket,1).status==Status::reconcile && !h.retire(ticket),"unknown");
    f.mode=Mode::accept;
    check(h.deliver(ticket,1).form==102 && h.complete(ticket),"confirmed");
    check(h.prepare(ticket,Event::consume,in,in).value==b.value,"same request");
    for (unsigned i=0;i<3;++i) check(h.deliver(ticket,i).form==101+i,"same receipt");
    check(f.creates==4 && f.lookups==4 && in.picks==picks && in.reads==1 &&
          in.rolls==3 && in.selections==1,"duplicate work");
    Ticket other=ticket;
    ++other.point;
    in.roster={{wolf,1}};
    check(h.prepare(other,Event::request,in,in).status==Status::ready,"second encounter");
    f.mode=Mode::collide;
    f.foreign=first.form;
    check(h.deliver(other,0).status==Status::reconcile && !h.complete(other),"duplicate form");
    f.mode=Mode::reject;
    check(h.deliver(other,0).status==Status::pending && h.deliver(ticket,0).form==101,"collision absent");
    check(h.retire(ticket) && !h.retire(ticket),"confirmed retirement");
    f.mode=Mode::collide;
    check(h.deliver(other,0).form==101 && f.last.number==2,"legitimate reuse");
    Ticket next=ticket;
    ++next.generation;
    f.mode=Mode::accept;
    check(h.prepare(next,Event::repopulate,in,in).status==Status::ready &&
          h.deliver(ticket,0).status==Status::stale && h.deliver(next,0).form==105,"new life");
    std::cout<<"group 9/37/40, refusal, lost reply, reentry, collision and reuse OK\n";
}

void reset() {
    for (auto status : {Status::invalid,Status::capacity}) {
        Stand f;
        BirthHandoff h(50,3,f);
        Inputs in;
        in.roster=status==Status::invalid ? Roster{{wolf,1},{0x9AD8,1}} : Roster{{wolf,4}};
        auto next=ticket;
        ++next.generation;
        check(h.prepare(ticket,Event::request,in,in).status==status,"expected stock fallback");
        in.roster={{wolf,1}};
        check(!h.retire(next) && h.prepare(ticket,Event::request,in,in).status==status &&
              h.prepare(next,Event::repopulate,in,in).status==Status::stale &&
              in.selections==1 && !f.creates,"unauthorized replacement");
        check(h.retire(ticket) && !h.retire(ticket),"terminal reset");
        check(h.prepare(next,Event::repopulate,in,in).status==Status::ready && in.selections==2 &&
              h.deliver(next,0).status==Status::ready && h.complete(next),"fallback blocked next generation");
    }
    Stand f;
    Inputs in;
    BirthHandoff orphan(50,3,f);
    check(orphan.prepare(ticket,Event::consume,in,in).status==Status::reconcile &&
          !orphan.retire(ticket) && !in.reads && !f.creates,"orphan reset");
    std::cout<<"stock fallback, capacity and orphan reset OK\n";
}

void allocationFailures() {
    std::size_t last{};
    for (unsigned run=0;run<4;++run) {
        Stand f;
        BirthHandoff h(50,5,f);
        Inputs in;
        fault::count=0;
        if (run) fault::fail=last+1-run;
        try {
            const auto group=h.prepare(ticket,Event::request,in,in);
            check(!run && group.status==Status::ready,"failure not injected");
            last=fault::count;
            check(last>3,"allocation baseline");
        } catch (const std::bad_alloc&) {
            fault::fail=0;
            check(run && !h.retire(ticket) && !h.complete(ticket) &&
                  !h.prepare(ticket,Event::consume,in,in).value,"retired incomplete input");
            auto b=h.prepare(ticket,Event::request,in,in);
            check(b.status==Status::ready && in.reads==1 && in.selections==1 &&
                  in.rolls==3 && !f.creates,"reselected after failure");
        }
    }
    Stand f;
    BirthHandoff h(50,5,f);
    Inputs in;
    check(h.prepare(ticket,Event::request,in,in).status==Status::ready,"reserve");
    fault::fail=fault::count+1;
    try { h.deliver(ticket,0); throw std::logic_error("missing receipt allocation failure"); }
    catch (const std::bad_alloc&) { fault::fail=0; }
    check(!h.retire(ticket) && h.deliver(ticket,0).form==101 &&
          f.creates==1 && f.lookups==1,"lost acknowledgement after allocation");
    std::cout<<"3 interrupted preparations and receipt allocation recovered OK\n";
}

#ifdef KOMP_RELEASE_BASE
void playback() {
    std::cout<<"profile source "<<sourceSignature<<'\n';
    // Enumerate each compiled role, never replay a roster from another build.
    const auto& profiles=compiledProfiles().profiles;
    check(profiles.size()==47 && !profiles.contains(0x343AA),"unexpected profiles");
    unsigned tested=0;
    for (unsigned level : {1u,40u,255u,256u,300u,372u}) {
        Inputs in;
        in.hero=level;
        Stand f;
        BirthHandoff h(50,5,f);
        for (const auto& pair:profiles) {
            const auto id=pair.first;
            const Ticket t{50,id,id,1,Origin::direct,true};
            auto b=h.prepare(t,Event::request,in,in);
            check(b.status==Status::ready && b.value->size()==1,"missing body");
            auto& m=b.value->front();
            check(m.life.species==id && m.parent==level && m.life.level==
                  (level*m.life.face+79u)/80u,"wrong source");
            check(h.deliver(t,0).status==Status::ready && h.complete(t) &&
                  h.prepare(t,Event::consume,in,in).value==b.value,"release delivery");
            ++tested;
        }
        check(f.creates==47 && !f.lookups && in.reads==47 && !in.selections,"extra reads");
    }
    Stand f;
    Inputs in;
    BirthHandoff h(50,5,f);
    in.roster={{0x1E649,1},{0x343AA,1}};
    const auto rejected=h.prepare(ticket,Event::request,in,in);
    check(rejected.status==Status::invalid && !rejected.value &&
          h.deliver(ticket,0).status==Status::stale && !f.creates && !f.lookups,"unsupported lich");
    std::cout<<tested<<" inputs, mixed group refused before delivery\n";
}
#else
void playback() {
    using Clock=std::chrono::steady_clock;
    unsigned count=0;
    long long nanoseconds=0;
    for (const UID campaign : {239,240,251,262}) {
        Inputs in;
        in.hero=campaign==262 ? 300u : 15u;
        Stand f;
        BirthHandoff h(campaign,64,f);
        unsigned ok=0,skipped=0;
        for (const auto& c:captures) {
            if (campaign!=c.campaign) continue;
            const Ticket t{campaign,c.point,c.source,1,Origin::list,true};
            in.roster=c.members;
            auto batch=h.prepare(t,Event::request,in,in);
            if (batch.status!=Status::ready) {
                for (auto row:c.members) skipped+=row.count;
                check(!batch.value && h.deliver(t,0).status==Status::stale,"unsupported leaked");
                continue;
            }
            const auto sent=f.creates;
            const auto start=Clock::now();
            for (std::size_t i=0;i<batch.value->size();++i)
                check(h.deliver(t,i).status==Status::ready,"fresh");
            nanoseconds+=std::chrono::duration_cast<std::chrono::nanoseconds>(Clock::now()-start).count();
            check(h.complete(t),"missing member");
            for (std::size_t i=0;i<batch.value->size();++i)
                check(h.deliver(t,i).status==Status::ready,"repeat");
            check(f.creates==sent+batch.value->size() && !f.lookups,"duplicate callbacks");
            ok+=static_cast<unsigned>(batch.value->size());
        }
        check(ok==(campaign==239||campaign==262?26u:29u) &&
              skipped==(campaign==239?2u:campaign==262?5u:0u),"capture counts");
        count+=ok;
        std::cout<<campaign<<": "<<ok<<" confirmations, "<<skipped<<" stock\n";
    }
    std::cout<<count<<" local dispatches "<<nanoseconds<<" ns (no TES timing)\n";
}
#endif
// The parent harness runs the pinned TES functions with isolated memory.
// On the second wolf the adapter deliberately loses the first confirmation.
struct Reader final : Factory {
    Receipt exchange() {
        std::cout << std::endl;
        Attempt owner{};
        FormID handle{};
        if (!(std::cin>>owner.campaign>>owner.life>>owner.number>>handle))
            throw std::runtime_error("native reader refused");
        // Only this test stand maps each isolated VM to a synthetic handle.
        // Real TES form numbers have no such relationship to the life ID.
        if (!owner.life || owner.life>UINT32_MAX-0xF000u || handle!=0xF000u+owner.life)
            return {owner,Outcome::unknown,0};
        return {owner,Outcome::present,handle};
    }
    Receipt create(Attempt key,const MobInit& m,const NumericInit& n) override {
        std::cout<<"create "<<key.campaign<<' '<<key.life<<' '<<key.number<<' '
                 <<m.life.species<<' '<<m.traits.flags<<' '<<n.level;
        for (auto v:n.attributes) std::cout<<' '<<unsigned(v);
        for (auto v:n.resources) std::cout<<' '<<v;
        for (auto v:n.skills) std::cout<<' '<<unsigned(v);
        std::cout<<' '<<n.attack<<' '<<n.count;
        for (unsigned i=0;i<n.count;++i)
            std::cout<<' '<<n.differences[i].actorValue<<' '<<UID(n.differences[i].amount);
        const auto result=exchange();
        if (key.life==2) return {key,Outcome::unknown,0};
        return result;
    }
    Receipt recover(Attempt key) override {
        std::cout<<"recover "<<key.campaign<<' '<<key.life<<' '<<key.number;
        return exchange();
    }
};
void readers() {
    Reader f;
    BirthHandoff h(50,5,f);
    Inputs in;
    auto t=ticket;
    for (auto level : {40u,255u,256u,300u}) {
        in.hero=level;
        if (level!=40) in.roster={{0x1E649,2}};
        const auto b=h.prepare(t,Event::request,in,in);
        check(b.status==Status::ready,"native input");
        for (std::size_t i=0;i<b.value->size();++i) {
            auto answer=h.deliver(t,i);
            if (level==40 && i==1) {
                check(answer.status==Status::reconcile,"lost acknowledgement");
                check(h.deliver(t,i).status==Status::reconcile,"wrong VM handle accepted");
                check(h.deliver(t,i).status==Status::reconcile,"wrong owner accepted");
                answer=h.deliver(t,i);
            }
            check(answer.status==Status::ready && h.deliver(t,i).form==answer.form,"native repeat");
        }
        check(h.complete(t),"native group");
        ++t.point;
    }
}
}
int main(int argc,char** argv) {
    if (argc==2 && std::string_view(argv[1])=="--readers") {
        readers();
        return 0;
    }
    interrupted();
    reset();
    allocationFailures();
    playback();
}
