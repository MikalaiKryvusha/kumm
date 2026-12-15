// Diagnostic 249. Observe one TES load on the pinned build. Never ship this mod.
#define NOMINMAX
#include <windows.h>
#include <cstdint>
#include <cstring>
#include "msprsdk_save.h"
MSPR_MOD_MANIFEST("krinik.trace.ingredient","KOMP ingredient observation","Krinik",0,1,0);

namespace {
using U = std::uint32_t;
using P = void*;
const MsprSdkApi* sdk;
MsprMod* mod;
MsprSubscription* subscription;
struct Effect { U code, magnitude, area, duration, range, parameter; };
struct Snapshot { Effect data[4]; };
template<class T> T get(P p, unsigned offset) {
    T value;
    std::memcpy(&value,static_cast<char*>(p)+offset,sizeof(value));
    return value;
}
bool snapshot(P form, U key, Snapshot& result) {
    __try {
        if (!form || get<U>(form,16)!=key || get<unsigned char>(form,8)!=0x19) return false;
        P node = static_cast<char*>(form)+0x68;
        for (unsigned i=0;i<4;i++) {
            if (!node) return false;
            P item = get<P>(node,0);
            if (!item) return false;
            if (get<uintptr_t>(item,0)!=sdk->gameBase+0x8658110) return false;
            result.data[i] = get<Effect>(item,8);
            node = get<P>(node,8);
        }
        return !node;
    } __except(sdk->faultHandled()) {
        return false;
    }
}
void read(U key) {
    auto lookup = reinterpret_cast<P(*)(U)>(sdk->gameBase+0x66114B0);
    Snapshot s{};
    if (!snapshot(lookup(key),key,s)) {
        sdk->logf(mod,"case249 incomplete %08X",key);
        return;
    }
    for (unsigned i=0;i<4;i++) {
        const auto& e=s.data[i];
        sdk->logf(mod,"case249 %08X %u +8 %08X %u %u %u %u %u",
            key,i,e.code,e.magnitude,e.area,e.duration,e.range,e.parameter);
    }
}
void onLoad(P,const MsprEvent* event) {
    const auto* info=static_cast<const MsprSaveEvent*>(event->data);
    if (!MSPR_SAVE_EVENT_HAS(info,phase) || info->phase!=MSPR_SAVE_TES_LOADING) return;
    read(0x3368F);
    read(0x50000840);
}
}
extern "C" __declspec(dllexport) int MsprSdkModInit(const MsprSdkApi* api,MsprMod* self) {
    if (!MSPR_API_COMPATIBLE(api) || !api->gameBase || api->gameTimeDateStamp!=0xf19077a4u ||
        api->gameSizeOfImage!=0x9e1e000u) return 1;
    if (std::memcmp(reinterpret_cast<P>(api->gameBase+0x66114b0),
                    "\x48\x89\x5c\x24\x08\x57\x48\x83\xec\x20\x48\x8b\x05\x7f\xa0\x99\x02",17)) return 1;
    sdk=api;
    mod=self;
    return api->subscribe(MSPR_EVENT_TES_SAVE,onLoad,nullptr,&subscription)==MSPR_OK?0:1;
}
