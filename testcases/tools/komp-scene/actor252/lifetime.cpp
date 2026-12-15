// Case 260. Only linked into the standalone AddressSanitizer test.
#include "numeric_init.hpp"
#include "catalogue.inc"
#include <sanitizer/asan_interface.h>
#include <iostream>

using namespace komp;
using namespace komp::birth;
namespace {
void require(bool ok,const char* why) {
    if (!ok) throw std::runtime_error(why);
}
struct Inputs final : Provider, Choices {
    Population& manager;
    Ticket ticket{5,0x65060,0x340CF,1,Origin::list,true};
    unsigned reads{},choices{},faces{},draws{};
    bool refuse=true;
    explicit Inputs(Population& p) : manager(p) {}
    std::optional<unsigned> parent(Ticket) override { ++reads; return 116; }
    std::optional<Roster> select(Ticket,unsigned) override {
        ++choices;
        return Roster{{0x6E912,2},{0x25314,1}};
    }
    std::optional<Roster> recover(Ticket) override { throw std::logic_error("unexpected recovery"); }
    std::optional<unsigned> face(UID,UID) override { ++faces; return 80; }
    std::optional<unsigned> pick(UID,UID uid,std::size_t n,unsigned) override {
        ++draws;
        if (uid==2 && n==1 && refuse) {
            require(manager.prepare(ticket,Event::request,*this,*this).status==Status::busy,"reentry");
            require(!manager.retire(ticket),"recursive retirement");
            refuse=false;
            throw std::bad_alloc();
        }
        return 0;
    }
};

std::shared_ptr<const Group> lifetime() {
    Population manager(5,16);
    Inputs inputs(manager);
    auto t=inputs.ticket;
    try {
        manager.prepare(t,Event::request,inputs,inputs);
        throw std::runtime_error("expected allocation failure");
    } catch (const std::bad_alloc&) {
        require(!inputs.refuse && inputs.draws==4,"incorrect interruption");
    }
    auto pending=manager.prepare(t,Event::consume,inputs,inputs);
    require(!pending.value && pending.status==Status::pending && !manager.retire(t),"partial result");
    auto ready=manager.prepare(t,Event::request,inputs,inputs);
    require(ready.status==Status::ready && ready.value && ready.value->size()==3,"resume");
    require(inputs.reads==1 && inputs.choices==1 && inputs.faces==3 && inputs.draws==7,"redraw");
    const auto* original=ready.value->data();
    const auto* item=original->inventory.data();
    const auto* spell=original->abilities.data();
    for (FormID id=1;id<=10000;++id) {
        Ticket other{5,id,0x25314,1,Origin::direct,true};
        auto group=manager.prepare(other,Event::request,inputs,inputs);
        require(group.status==Status::ready && group.value->size()==1,"distinct point");
    }
    // Both the encounter and input tables now have 10,001 live entries.
    for (FormID id=1;id<=10000;++id) {
        require(manager.retire({5,id,0x25314,1,Origin::direct,true}),"retire distinct");
    }
    auto repeat=manager.prepare(t,Event::consume,inputs,inputs);
    require(repeat.value==ready.value && repeat.value->data()==original,"rehash");
    require(manager.retire(t),"retire first");
    ++t.generation;
    auto next=manager.prepare(t,Event::repopulate,inputs,inputs);
    require(next.status==Status::ready && next.value->at(0).life.uid>10000 &&
            next.value->data()!=original,"new generation");
    require(manager.prepare(inputs.ticket,Event::request,inputs,inputs).status==Status::stale,"stale");
    require(item==original->inventory.data() && spell==original->abilities.data() &&
            item->id==0x228E2 && spell->magnitude==20,"retained dependencies");
    return ready.value;
}
}

int main() try {
    auto probe=std::make_unique<unsigned char[]>(19);
    require(!__asan_address_is_poisoned(probe.get()+18) &&
            __asan_address_is_poisoned(probe.get()+19),"ASan inactive");
    auto retained=lifetime();
    std::weak_ptr<const Group> observer=retained;
    auto last=retained;
    retained.reset();
    require(!observer.expired() && last.use_count()==1,"owning reader");
    const auto& wolf=last->at(0);
    require(wolf.life.uid==1 && wolf.life.level==116 && wolf.inventory.at(0).id==0x228E2 &&
            wolf.abilities.at(0).magnitude==20 && wolf.spells.at(0).id==0x2B554,"after manager");
    auto encoded=numericInput(wolf);
    require(encoded && encoded->count==2 && encoded->skills[0]==1,"retained numeric input");
    last.reset();
    require(observer.expired(),"group retained without readers");
    std::cout << "ASan active, 10000 retirements, reentry, throw and retry, owner release passed\n";
} catch (const std::exception& e) {
    std::cerr << "FAIL " << e.what() << '\n';
    return 1;
}
