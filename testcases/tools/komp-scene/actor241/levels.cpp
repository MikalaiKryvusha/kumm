// Same compiled source and manager as 241. Only export the personal
// decision fields used by the offline level consumer experiment.
#include "mob_init.hpp"
#include <iostream>
#include <string_view>
struct Captured {
    komp::FormID point, source;
    unsigned parent;
    std::vector<komp::Member> members;
};
#include "profiles.inc"

namespace {
using namespace komp;
using namespace komp::birth;
struct Inputs final : Provider, Choices {
    unsigned level=0;
    std::vector<unsigned> draws{0,0};
    std::optional<unsigned> parent(Ticket) override { return level; }
    std::optional<Roster> select(Ticket,unsigned) override { throw std::logic_error("direct"); }
    std::optional<Roster> recover(Ticket) override { throw std::logic_error("direct"); }
    std::optional<unsigned> face(UID,UID) override { return 80; }
    std::optional<unsigned> pick(UID,UID,std::size_t index,unsigned) override { return draws.at(index); }
};
}
int main(int argc, char** argv) {
    Population p(1,1);
    Inputs inputs;
    FormID point=1;
    if (argc==2 && std::string_view(argv[1])=="inventory") {
        struct Case { FormID species; unsigned level; std::vector<unsigned> picks; };
        for (auto c : std::vector<Case>{{0x25314,6,{85,0,75,0}},{0x25314,9,{85,11,75,3,74}},
                                       {0x25314,1,{84,74}},{0x6E912,37,{0,0}},{0x1E649,19,{0,0}},
                                       {0x25314,9,{85,9,75,0,74}}}) {
            inputs.level=c.level;
            inputs.draws=c.picks;
            auto out=p.prepare({1,point++,c.species,1,Origin::direct,true},Event::request,inputs,inputs);
            if (out.status!=Status::ready || out.value->size()!=1) return 1;
            const auto& m=out.value->front();
            std::cout << m.life.species << ' ' << m.traits.flags << ' ' << m.life.level;
            for (auto& i : m.inventory)
                std::cout << ' ' << i.id << ' ' << i.count << ' ' << i.type;
            std::cout << '\n';
        }
        return std::cout ? 0 : 1;
    }
    if (argc!=1) return 1;
    for (FormID species : {0x25314u,0x1E649u,0x6E912u,0x1E5F6u}) {
        for (auto level : {1u,15u,19u,255u,256u,372u,32767u}) {
            inputs.level=level;
            Ticket ticket{1,point++,species,1,Origin::direct,true};
            auto out=p.prepare(ticket,Event::request,inputs,inputs);
            if (out.status!=Status::ready || out.value->size()!=1) return 1;
            const auto& m=out.value->front();
            std::cout << m.life.uid << ' ' << m.life.species << ' ' << m.traits.flags
                      << ' ' << m.life.level << '\n';
        }
    }
    return std::cout ? 0 : 1;
}
