// Standalone case 267. The emulator sends its observations synchronously;
// no memory location or operation from this executable crosses into a game.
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
            require(r.observe({other,no,no,true},true)==Step::reconcile);
        require(r.observe({owner,fault,no,true})==Step::reconcile);
        require(r.observe({owner,no,fault,true})==Step::reconcile);
        require(r.observe({owner,no,yes,true})==Step::reconcile);
        require(r.observe({owner,yes,no,true})==Step::reconcile);
        require(r.observe({owner,no,no,true})==Step::insertForm);
        require(r.observe({owner,yes,no,false})==Step::reconcile);
        require(r.observe({owner,yes,no,true})==Step::addProcess);
        require(r.observe({owner,no,no,true})==Step::reconcile);
        require(r.observe({owner,yes,yes,true},true)==Step::registered);
        require(r.observe({owner,yes,no,true})==Step::reconcile);
        require(r.observe({owner,yes,yes,true})==Step::registered);
    }
    Registration cancelled(owner);
    require(cancelled.observe({owner,no,no,true})==Step::insertForm);
    require(cancelled.observe({owner,yes,no,false},true)==Step::reconcile);
    require(cancelled.observe({owner,yes,no,true})==Step::withdrawForm);
    require(cancelled.observe({owner,no,no,true})==Step::detached);
    require(cancelled.observe({owner,yes,no,true})==Step::reconcile);
    require(cancelled.observe({owner,no,no,true})==Step::detached);
    Registration unused(owner);
    require(unused.observe({owner,no,no,true},true)==Step::detached);
    std::cout<<"PASS ownership, pending writes, cancelled and registered states\n";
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
        char map,process;
        bool settled,cancel;
        if (!job || action!="see" || !(std::cin>>map>>process>>settled>>cancel)) return 2;
        const auto step=job->observe({b,state(map),state(process),settled},cancel);
        switch (step) {
            case Step::reconcile: std::cout<<"hold"; break;
            case Step::insertForm: std::cout<<"insert"; break;
            case Step::addProcess: std::cout<<"add"; break;
            case Step::withdrawForm: std::cout<<"withdraw"; break;
            case Step::detached: std::cout<<"detached"; break;
            case Step::registered: std::cout<<"registered"; break;
        }
        std::cout<<std::endl;
    }
}
