// Case 257. Boundary controls and allocations of the numeric conversion only.
#include "numeric_init.hpp"
#include <chrono>
#include <cstdlib>
#include <iostream>
#include <new>
using namespace komp;
using namespace komp::birth;
static unsigned allocations=0;
void* operator new(std::size_t n) {
    ++allocations;
    if (void* p=std::malloc(n?n:1)) return p;
    throw std::bad_alloc();
}
void operator delete(void* p) noexcept { std::free(p); }
void operator delete(void* p,std::size_t) noexcept { std::free(p); }
namespace {
void require(bool ok) {
    if (!ok) throw std::runtime_error("numeric contract");
}
__declspec(noinline) auto convert(const MobInit& m) { return numericInput(m); }
}
int main() try {
    MobInit m{};
    m.life.level=1;
    m.current=m.maximum={1,0,0};
    require(convert(m).value().count==0);
    m.maximum.health=2;
    require(!convert(m));
    m.current=m.maximum={0,0,0};
    require(!convert(m));
    m.current=m.maximum={65535,65535,0};
    m.attack=65535;
    m.traits.attributes.fill(255);
    m.combat=m.magic=m.stealth=255;
    require(convert(m).value().count==0);
    m.traits.flags=128;
    require(!convert(m));
    m.traits.flags=0;
    m.life.level=32768;
    require(!convert(m));
    m.life.level=0;
    require(!convert(m));
    m.life.level=32767;
    m.attack=65536;
    require(!convert(m));
    m.attack=65535;
    m.traits.attributes[7]=256;
    require(!convert(m));
    m.traits.attributes[7]=255;
    m.current=m.maximum={0x1000000,65536,65536};
    m.combat=m.magic=m.stealth=256;
    auto valid=convert(m);
    require(valid && valid->count==6 && valid->resources[2]==65535 &&
            valid->differences[2].amount==1 && valid->differences[5].amount==256);
    for (UID v : {UID(0x1000001),UID(0x1020000),UID(INT32_MAX),UID(INT32_MAX)+1,UINT64_MAX}) {
        m.current.health=m.maximum.health=v;
        require(!convert(m));
    }
    m.current.health=m.maximum.health=262148;
    constexpr int runs=100000;
    using Clock=std::chrono::steady_clock;
    const auto start=Clock::now();
    auto initial=allocations;
    unsigned checksum=0;
    for (int n=0;n<runs;++n) {
        m.combat=(n%2)?255:257;
        const auto value=convert(m);
        if (!value) return 2;
        checksum+=value->count;
    }
    const auto extra=allocations-initial;
    const auto duration=std::chrono::duration_cast<std::chrono::nanoseconds>(Clock::now()-start).count();
    require(checksum==550000 && !extra);
    std::cout << "100000 projections, ns " << duration << ", new calls " << extra << '\n';
} catch (const std::exception& e) {
    std::cerr << "FAIL " << e.what() << '\n';
    return 1;
}
