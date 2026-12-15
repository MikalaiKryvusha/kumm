// Exact face census of the real level manager. No TES code or game RNG.
#include "encounter.hpp"
#include <iostream>

using namespace komp;
namespace {
struct Census final : Provider {
    unsigned hero{},roll{},reads{},calls{};
    std::optional<unsigned> parent(Ticket) override { ++reads; return hero; }
    std::optional<Roster> select(Ticket,unsigned) override { throw std::logic_error("unexpected list"); }
    std::optional<Roster> recover(Ticket) override { throw std::logic_error("recovery"); }
    std::optional<unsigned> face(UID,UID) override { ++calls; return roll; }
};
}
int main() {
    Census source;
    for (unsigned hero : {1u,2u,10u,15u,40u,50u,79u,80u,81u,100u,300u,301u,26478u,26479u,32767u}) {
        EncounterManager manager(1,1);
        source.hero=hero;
        source.reads=source.calls=0;
        for (unsigned face=0;face<100;++face) {
            source.roll=face;
            Ticket ticket{1,face+1,0x6E912,1,Origin::direct,true};
            auto result=manager.resolve(ticket,Event::request,source);
            auto again=manager.resolve(ticket,Event::consume,source);
            if (result.value!=again.value || result.status!=again.status) return 1;
            std::cout << hero << ' ' << face << ' ';
            if (result.status==Status::overflow && !result.value) {
                std::cout << "overflow\n";
            } else {
                if (result.status!=Status::ready || !result.value || result.value->members.size()!=1)
                    return 2;
                const auto& member=result.value->members.front();
                if (member.face!=face || member.uid!=face+1) return 3;
                std::cout << member.level << '\n';
            }
        }
        if (source.calls!=100 || source.reads!=100) return 4;
    }
    source.hero=0;
    EncounterManager guard(1,1);
    auto invalid=guard.resolve({1,1,0x6E912,1,Origin::direct,true},Event::request,source);
    return invalid.status==Status::invalid && !invalid.value && source.calls==100 ? 0 : 5;
}
