// Case 255. Output wide values only. Encoding in native-sized fields is tested separately.
#include "numeric_init.hpp"
#include "catalogue.inc"
#include <iostream>
#include <charconv>
#include <string_view>

using namespace komp;
using namespace komp::birth;
namespace {
struct Samples final : Provider, Choices {
    unsigned level=0;
    std::optional<unsigned> parent(Ticket) override { return level; }
    std::optional<Roster> select(Ticket,unsigned) override { throw std::logic_error("direct"); }
    std::optional<Roster> recover(Ticket) override { throw std::logic_error("direct"); }
    std::optional<unsigned> face(UID,UID) override { return 80; }
    std::optional<unsigned> pick(UID,UID,std::size_t,unsigned) override { return 0; }
};
}
int main(int argc,char** argv) {
    Samples s;
    std::vector<unsigned> levels;
    bool native=argc>1 && std::string_view(argv[1])=="--native";
    for (int i=native?2:1;i<argc;++i) {
        std::string_view text=argv[i];
        unsigned value{};
        auto result=std::from_chars(text.data(),text.data()+text.size(),value);
        if (result.ec!=std::errc{} || result.ptr!=text.data()+text.size() || !value || value>32767)
            return 1;
        levels.push_back(value);
    }
    if (levels.empty()) levels={1,15,19,115,116,124,255,256,372,32767};
    for (unsigned level : levels) {
        Population p(1,64);
        s.level=level;
        for (auto& pair:compiledProfiles().profiles) {
            Ticket t{1,pair.first,pair.first,1,Origin::direct,true};
            auto b=p.prepare(t,Event::request,s,s);
            if (b.status!=Status::ready || b.value->size()!=1) return 1;
            const auto& m=b.value->front();
            if (native) {
                auto input=numericInput(m);
                if (!input) return 2;
                std::cout << m.life.species << ' ' << input->level;
                for (auto v:input->attributes) std::cout << ' ' << unsigned(v);
                for (auto v:input->resources) std::cout << ' ' << v;
                for (auto v:input->skills) std::cout << ' ' << unsigned(v);
                std::cout << ' ' << input->attack << ' ' << input->count;
                for (unsigned j=0;j<input->count;++j) {
                    const auto& part=input->differences[j];
                    std::cout << ' ' << part.actorValue << ' ' << static_cast<UID>(part.amount);
                }
                std::cout << '\n';
                continue;
            }
            std::cout << m.life.species << ' ' << m.life.level << ' ' << m.traits.flags;
            for (auto a:m.traits.attributes) std::cout << ' ' << a;
            std::cout << ' ' << m.maximum.health << ' ' << m.maximum.magicka << ' ' << m.maximum.fatigue
                      << ' ' << m.combat << ' ' << m.magic << ' ' << m.stealth << ' ' << m.attack << '\n';
        }
    }
    return std::cout ? 0 : 1;
}
