// Standalone case 270, replaces 267. The emulator sends its observations
// synchronously; no memory location or operation from this executable
// crosses into a game.
#include "registration.hpp"
#include <iostream>
#include <optional>
#include <string>

using namespace komp;
using namespace komp::birth;
namespace {
void require(bool ok) {
    if (!ok) throw std::runtime_error("registration invariant");
}
constexpr Binding owner{{71,2,1},0xFF000829};
constexpr Membership yes=Membership::owned, no=Membership::missing;
void cases() {
    for (auto fault : {Membership::unknown,Membership::conflict}) {
        Registration r(owner);
        for (auto other : {Binding{{72,2,1},owner.form},Binding{{71,1,1},owner.form},
                           Binding{{71,2,2},owner.form},Binding{owner.owner,owner.form+1}})
            require(r.observe({other,yes,no,no,true},true)==Step::reconcile);
        require(r.observe({owner,fault,no,no,true},true)==Step::reconcile);
        require(r.observe({owner,no,no,no,true})==Step::reconcile); // body lost before any order
        require(r.observe({owner,yes,fault,no,true})==Step::reconcile);
        require(r.observe({owner,yes,no,fault,true})==Step::reconcile);
        require(r.observe({owner,yes,no,yes,true})==Step::reconcile);
        require(r.observe({owner,yes,yes,no,true})==Step::reconcile);
        // None of the refused observations above may have left a cancellation.
        require(r.observe({owner,yes,no,no,true})==Step::insertForm);
        require(r.observe({owner,yes,yes,no,false})==Step::reconcile);
        require(r.observe({owner,yes,yes,no,true})==Step::addProcess);
        require(r.observe({owner,yes,no,no,true})==Step::reconcile);
        require(r.observe({owner,yes,yes,yes,true},true)==Step::registered);
        require(r.observe({owner,yes,yes,no,true})==Step::reconcile);
        require(r.observe({owner,no,yes,yes,true},true)==Step::reconcile);
        require(r.observe({owner,yes,yes,yes,true})==Step::registered);
    }
    Registration cancelled(owner);
    require(cancelled.observe({owner,yes,no,no,true})==Step::insertForm);
    require(cancelled.observe({owner,yes,yes,no,false},true)==Step::reconcile);
    require(cancelled.observe({owner,yes,yes,no,true})==Step::destroy);
    // The call never started: the same order again, never a new insertion.
    require(cancelled.observe({owner,yes,yes,no,true})==Step::destroy);
    require(cancelled.observe({owner,yes,Membership::conflict,no,true})==Step::reconcile);
    // The call started, its reply is still open. Then the body is gone.
    require(cancelled.observe({owner,no,no,no,false})==Step::reconcile);
    require(cancelled.observe({owner,no,no,no,true})==Step::destroyed);
    // The number is somebody else's now, both registries may show it.
    for (auto map : {no,yes,Membership::conflict,Membership::unknown})
        require(cancelled.observe({{{71,9,1},owner.form},no,map,map,true},true)==Step::destroyed);
    Registration unused(owner);
    require(unused.observe({owner,yes,no,no,true},true)==Step::destroy);
    require(unused.observe({owner,no,no,no,true})==Step::destroyed);
    std::cout<<"PASS ownership, pending writes, one destruction and registered states\n";
}

Membership state(char c) {
    switch (c) {
        case 'Y': return yes;
        case 'N': return no;
        case 'X': return Membership::conflict;
        case '?': return Membership::unknown;
        default: throw std::invalid_argument("invalid observation");
    }
}
}
int main(int argc,char**) {
    if (argc==1) { cases(); return 0; }
    std::optional<Registration> job;
    Binding b{};
    std::string action;
    while (std::cin>>action) {
        if (!(std::cin>>b.owner.campaign>>b.owner.life>>b.owner.number>>b.form)) return 2;
        if (action=="start") {
            job.emplace(b);
            std::cout<<"started"<<std::endl;
            continue;
        }
        char body,map,process;
        bool settled,cancel;
        if (!job || action!="see" || !(std::cin>>body>>map>>process>>settled>>cancel)) return 2;
        const auto step=job->observe({b,state(body),state(map),state(process),settled},cancel);
        switch (step) {
            case Step::reconcile: std::cout<<"hold"; break;
            case Step::insertForm: std::cout<<"insert"; break;
            case Step::addProcess: std::cout<<"add"; break;
            case Step::destroy: std::cout<<"destroy"; break;
            case Step::destroyed: std::cout<<"destroyed"; break;
            case Step::registered: std::cout<<"registered"; break;
        }
        std::cout<<std::endl;
    }
}
