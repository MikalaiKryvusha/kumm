// Diagnostic 239 for Steam 1.512.105.0. [NOT-TESTED] Never package with Full.
// 240 also calls the stock read-only form lookup. No changes to engine arguments.
#define NOMINMAX
#include <windows.h>
#include <intrin.h>
#include <cstdio>
#include <cstdint>
#include <cstring>
#include <atomic>
#include "encounter.hpp"
#ifdef KOMP_MOB_INPUT
#include "mob_init.hpp"
#include "catalogue.inc"
#ifdef KOMP_NUMERIC
#include "numeric_init.hpp"
#endif
#endif
#include "msprsdk_save.h"
#include "msprsdk_scene.h"

MSPR_MOD_MANIFEST("krinik.trace.birth", "KOMP actor observation", "Krinik", 0, 5, 0);

namespace {
using U=uint32_t;
using P=void*;
using W=uint16_t;
struct Event {
    uint64_t object;
    U tid,stage,id,base,detail;
    LONG complete;
};
static_assert(sizeof(Event)==32);
constexpr U limit=262144;
struct Journal {
    LONG count;
    U pid,version,installed;
    Event events[limit];
};
Journal* journal;
uintptr_t image;
thread_local P building;
thread_local P activeFile;
MsprSubscription* paired;
const MsprSdkApi* diagnosticApi;
template<class T> T get(P p, U offset){
    T v;
    memcpy(&v,static_cast<char*>(p)+offset,sizeof(v));
    return v;
}
U id(P p){return p?get<U>(p,0x10):0;}
bool actor(P p){return p && (get<uint8_t>(p,8)==0x32 || get<uint8_t>(p,8)==0x33);}
void append(U stage,uint64_t value,U ref,U base,U detail){
    U n=static_cast<U>(InterlockedIncrement(&journal->count)-1);
    if(n>=limit)return;
    auto& e=journal->events[n];
    e.object=value;
    e.tid=GetCurrentThreadId();
    e.stage=stage;
    e.id=ref;
    e.base=base;
    e.detail=detail;
    InterlockedExchange(&e.complete,1);
}
void record(U stage,P p,U ref=0,U base=0,U detail=0){
    append(stage,reinterpret_cast<uintptr_t>(p),ref,base,detail);
}
uint64_t clockTicks(){
    LARGE_INTEGER q{};
    QueryPerformanceCounter(&q);
    return static_cast<uint64_t>(q.QuadPart);
}
// 41/42 store the start QPC and elapsed ticks. 43 is the time at
// consumption. An invalid duration disqualifies this performance capture.
void timing(U event,uint64_t begin,uint64_t end,U key,U site){
    if(!begin || end<begin || end-begin>UINT32_MAX)record(92,nullptr);
    else append(event,begin,key,static_cast<U>(end-begin),site);
}
#include "requests.hpp"
// Some fields in TES records in LoadForm are unresolved. Do not follow a base,
// cell or inventory pointer to fetch its identity until it has been linked.
void state(U stage,P p,U detail=0){
    if(actor(p))record(stage,p,id(p),get<P>(p,0x50)!=nullptr,detail);
}
P (*crea)(P),(*npc)(P);
P (*creaAdd)(P,bool),(*npcAdd)(P,bool);
template<class F,class... Args> P construct(U code,F fn,P p,Args... args){
    P outer=building;
    building=p;
    record(code,p);
    P result=fn(p,args...);
    state(code+1,result);
    building=outer;
    return result;
}
P creature(P a){return construct(10,crea,a);}
P character(P a){return construct(12,npc,a);}
P directCreature(P a,bool add){return construct(add?14:16,creaAdd,a,add);}
P directCharacter(P a,bool add){return construct(add?18:20,npcAdd,a,add);}

// Scope the source to ConstructObject. The header may only be decoded inside
// the original, so read it at the matching typed factory entry, never earlier.
int (*constructObject)(P,P,bool);
int sourceScope(P handler,P file,bool skip){
    P outer=activeFile;
    activeFile=file;
    int status=constructObject(handler,file,skip);
    activeFile=outer;
    return status;
}
P (*createRef)(uint8_t,bool);
P reference(uint8_t kind,bool add){
    auto site=reinterpret_cast<uintptr_t>(_ReturnAddress())-image;
    if(kind==0x32 || kind==0x33){
        if(site>=0x9e1e000u)record(90,nullptr);
        else if(site==0x66263dd && activeFile)
            record(37,activeFile,get<U>(activeFile,0x260),get<U>(activeFile,0x254),kind);
        else record(38,nullptr,0,kind,static_cast<U>(site));
    }
    return createRef(kind,add);
}
int (*modifier)(P);
int beforeSelection(P extra){
    auto site=reinterpret_cast<uintptr_t>(_ReturnAddress())-image;
    if(site>=0x9e1e000u)record(90,nullptr);
    else if(site==0x6656981 || site==0x693e65d){
        // Both callers pass the address of the embedded extra list.
        P point=static_cast<char*>(extra)-0x88;
        if(site==0x6656981)playback::begin(point);
        record(39,point,id(point),id(get<P>(point,0x50)),static_cast<U>(site));
        auto start=clockTicks();
        int value=modifier(extra);
        auto stop=clockTicks();
        timing(41,start,stop,id(point),static_cast<U>(site));
        return value;
    }
    return modifier(extra);
}
int16_t (*readLevel)(P);
int16_t parentLevel(P p){
    auto site=reinterpret_cast<uintptr_t>(_ReturnAddress())-image;
    if(site!=0x665698f && site!=0x693e66b)return readLevel(p);
    auto start=clockTicks();
    int16_t level=readLevel(p);
    auto stop=clockTicks();
    record(40,p,id(p),static_cast<W>(level),static_cast<U>(site));
    if(site==0x665698f)playback::parent(p,level);
    timing(42,start,stop,id(p),static_cast<U>(site));
    auto a=clockTicks();
    auto b=clockTicks();
    timing(44,a,b,0,static_cast<U>(site));
    return level;
}
void (*merge)(P,P);
void beginConsumption(P target,P source){
    auto site=reinterpret_cast<uintptr_t>(_ReturnAddress())-image;
    if(site==0x693e758){
        auto now=clockTicks();
        // Only this caller passes &point->chosenCreatures in RDX.
        P point=static_cast<char*>(source)-0x110;
        append(43,now,id(point),get<uint8_t>(point,0x130),static_cast<U>(site));
    }
    merge(target,source);
    if(site==0x6656ab0)playback::copied(target,target,59);
    if(site==0x693e758)playback::copied(target,source,60);
}

void (*indexForm)(P,U,P);
void indexEvent(P map,U key,P value){
    const bool own=building && value==building && reinterpret_cast<uintptr_t>(map)==image+0x8fab540;
    if(own)record(22,value,key);
    indexForm(map,key,value);
    if(own)record(23,value,key);
#ifdef KOMP_READBACK
    // At this point only TESForm exists. Never follow a reference field yet.
    if(own){
        const auto lookup=reinterpret_cast<P(*)(U)>(image+0x66114b0);
        const auto found=lookup(key);
        record(62,found,key,id(value),found==value);
    }
#endif
}
void (*processList)(P,P,bool,bool,P);
void processEvent(P list,P a,bool after,bool insert,P anchor){
    // Within Actor::Actor the REFR part is initialized but the final type is not.
    const bool own=building && a==building;
    if(own)record(24,a,id(a),get<P>(a,0x50)!=nullptr,after+2u*insert);
    processList(list,a,after,insert,anchor);
    if(own)record(25,a,id(a),get<P>(a,0x50)!=nullptr);
#ifdef KOMP_READBACK
    if(own){
        // Process type 3 uses the embedded list at manager+30. Only the
        // ordinary prepend is conclusive. Never traverse the world list.
        auto manager=get<P>(reinterpret_cast<P>(image),0x8fafcb0);
        bool low=manager && list==static_cast<char*>(manager)+0x30;
        record(63,list,id(a),low,after+2u*insert);
        record(64,low?get<P>(list,0):nullptr,id(a),get<P>(a,0x50)!=nullptr);
    }
#endif
}
bool (*readForm)(P,P);
bool load(P form,P file){
    state(26,form);
    bool ok=readForm(form,file);
    state(27,form,ok);
    return ok;
}
void (*list)(P,W,W,P);
void selectForms(P self,W level,W count,P result){
    auto site=reinterpret_cast<uintptr_t>(_ReturnAddress())-image;
    static thread_local bool selecting=false;
    if(selecting){
        // Nested LVLCs belong to the same selection. Trace, never claim them.
        if(site>=0x9e1e000u || site==0x6656a94 || site==0x693e781)
            playback::reject(97);
        else record(61,self,level,count,static_cast<U>(site));
        list(self,level,count,result);
        return;
    }
    // Return sites of preselection, local selection, inventory and summon.
    if(site>=0x9e1e000u)record(90,nullptr);
    else if(site==0x6656a94 || site==0x693e781 || site==0x6641d3f || site==0x660e68c)
        record(28,self,level,count,static_cast<U>(site));
    bool claimed=site==0x6656a94 && playback::claim(self,count);
    selecting=claimed;
    list(self,level,count,result);
    selecting=false;
    if(claimed)playback::confirm(result);
}
P (*cloneModel)(P,P);
P cloneEvent(P self,P point){
    if(point)record(29,point,id(point),id(self),get<uint8_t>(point,0x130));
    playback::consume(point,self);
    P result=cloneModel(self,point);
    record(30,point);
    return result;
}
P (*at)(P,P,P,P,P,P,P);
P createAt(P self,P base,P loc,P rot,P cell,P world,P existing){
    const bool observed=base && (get<uint8_t>(base,8)==0x23 || get<uint8_t>(base,8)==0x24);
    const U type=observed?id(base):0;
    auto site=reinterpret_cast<uintptr_t>(_ReturnAddress())-image;
    if(observed && site>=0x9e1e000u)record(90,nullptr);
    if(observed)record(31,existing,id(existing),type,site<0x9e1e000u?static_cast<U>(site):0);
    P result=at(self,base,loc,rot,cell,world,existing);
    if(observed)record(32,result,id(result),type);
    return result;
}
void (*inventory)(P),(*scripts)(P);
void items(P changes){
    state(33,get<P>(changes,8));
    inventory(changes);
}
void startScripts(P changes){
    state(34,get<P>(changes,8));
    scripts(changes);
}
void (*addCell)(P,P);
void cellEvent(P cell,P a){
    state(35,a,id(cell));
    addCell(cell,a);
}
void pairEvent(P,const MsprEvent* event){
    auto r=static_cast<const MsprRefPaired*>(event->data);
    if(MSPR_REF_HAS(r,refType) && (r->refType==0x32 || r->refType==0x33))
        record(36,r->tesRef,r->formId,r->baseFormId,r->phase);
}
bool openTrace(){
    wchar_t file[MAX_PATH];
#if defined(KOMP_NUMERIC)
    constexpr U version=262;
#elif defined(KOMP_MOB_INPUT)
    constexpr U version=251;
#elif defined(KOMP_READBACK)
    constexpr U version=240;
#else
    constexpr U version=239;
#endif
    swprintf_s(file,L"D:\\work\\ai_sandbox\\KUMM\\.work\\komp112\\actor%u\\events_%u.bin",version,GetCurrentProcessId());
    HANDLE h=CreateFileW(file,GENERIC_READ|GENERIC_WRITE,FILE_SHARE_READ,nullptr,CREATE_NEW,FILE_ATTRIBUTE_NORMAL,nullptr);
    if(h==INVALID_HANDLE_VALUE)return false;
    HANDLE m=CreateFileMappingW(h,nullptr,PAGE_READWRITE,0,sizeof(Journal),nullptr);
    CloseHandle(h);
    if(!m)return false;
    journal=static_cast<Journal*>(MapViewOfFile(m,FILE_MAP_WRITE,0,0,sizeof(Journal)));
    CloseHandle(m);
    if(!journal)return false;
    // A single, pre-touched append-only buffer, released with the process.
    memset(journal,0,sizeof(Journal));
    journal->pid=GetCurrentProcessId();
    journal->version=version;
    LARGE_INTEGER freq{};
    if(!QueryPerformanceFrequency(&freq) || freq.QuadPart<=0)return false;
    append(45,static_cast<uint64_t>(freq.QuadPart),0,0,0);
    return true;
}
}
extern "C" __declspec(dllexport) int MsprSdkModInit(const MsprSdkApi* api,MsprMod*){
    if(!MSPR_API_COMPATIBLE(api))return 1;
    diagnosticApi=api;
    image=api->gameBase;
    if(!image || api->gameTimeDateStamp!=0xf19077a4u || api->gameSizeOfImage!=0x9e1e000u)return 1;
    auto nt=reinterpret_cast<IMAGE_NT_HEADERS64*>(image+reinterpret_cast<IMAGE_DOS_HEADER*>(image)->e_lfanew);
    if(nt->FileHeader.TimeDateStamp!=0xf19077a4u || nt->OptionalHeader.SizeOfImage!=0x9e1e000u)return 1;
#ifdef KOMP_READBACK
    if(memcmp(reinterpret_cast<P>(image+0x66114b0),
        "\x48\x89\x5c\x24\x08\x57\x48\x83\xec\x20\x48\x8b\x05\x7f\xa0\x99\x02",17) ||
       memcmp(reinterpret_cast<P>(image+0x674b050),"\x48\x8b\x05\x59\x4c\x86\x02\xc3",8))return 1;
#endif
    // Compare the original prologues through the SDK even on a shared hook.
    #define OBS(rva,fn,orig,sig) {sizeof(MsprHookSpec),MSPR_HOOK_RELOCATE,"KOMP 239 " #fn, \
        reinterpret_cast<P>(image+rva),reinterpret_cast<P>(fn),reinterpret_cast<P*>(&orig), \
        reinterpret_cast<const uint8_t*>(sig),16,0,nullptr}
    MsprHookSpec specs[]={
        OBS(0x67dd250,beginConsumption,merge,"\x48\x85\xd2\x0f\x84\xc8\x01\x00\x00\x48\x8b\xc4\x55\x48\x83\xec"),
        OBS(0x6626080,sourceScope,constructObject,"\x40\x55\x56\x57\x41\x54\x41\x55\x41\x56\x41\x57\x48\x83\xec\x70"),
        OBS(0x657bcc0,reference,createRef,"\x48\x89\x5c\x24\x08\x48\x89\x74\x24\x10\x57\x48\x83\xec\x20\x0f"),
        OBS(0x6617700,beforeSelection,modifier,"\x48\x83\xec\x28\xb2\x24\xe8\x65\xfc\xff\xff\x48\x85\xc0\x74\x08"),
        OBS(0x65b1630,parentLevel,readLevel,"\x48\x89\x5c\x24\x08\x48\x89\x74\x24\x10\x57\x48\x83\xec\x20\x48"),
        OBS(0x666c670,creature,crea,"\x40\x53\x48\x83\xec\x20\x48\x8b\xd9\xe8\x62\x15\xf3\xff\x48\x8d"),
        OBS(0x6807990,character,npc,"\x40\x53\x48\x83\xec\x20\x48\x8b\xd9\xe8\x42\x62\xd9\xff\x48\x8d"),
        OBS(0x666c6d0,directCreature,creaAdd,"\x40\x53\x48\x83\xec\x20\x48\x8b\xd9\xe8\x52\x17\xf3\xff\x48\x8d"),
        OBS(0x6807a00,directCharacter,npcAdd,"\x40\x53\x48\x83\xec\x20\x48\x8b\xd9\xe8\x22\x64\xd9\xff\x48\x8d"),
        OBS(0x66121e0,indexEvent,indexForm,"\x48\x89\x5c\x24\x08\x48\x89\x6c\x24\x10\x48\x89\x74\x24\x18\x48"),
        OBS(0x6883390,processEvent,processList,"\x48\x89\x5c\x24\x08\x57\x48\x83\xec\x20\x48\x3b\x15\x67\xc3\xb9"),
        OBS(0x662c4e0,load,readForm,"\x48\x89\x5c\x24\x08\x48\x89\x6c\x24\x10\x48\x89\x74\x24\x18\x57"),
        OBS(0x68b5ed0,selectForms,list,"\x4d\x85\xc9\x0f\x84\x4b\x02\x00\x00\x48\x89\x5c\x24\x08\x48\x89"),
        OBS(0x693e590,cloneEvent,cloneModel,"\x48\x89\x5c\x24\x18\x55\x56\x57\x41\x54\x41\x55\x41\x56\x41\x57"),
        OBS(0x6627c60,createAt,at,"\x48\x89\x5c\x24\x08\x55\x56\x57\x41\x54\x41\x55\x41\x56\x41\x57"),
        OBS(0x6641ac0,items,inventory,"\x48\x89\x5c\x24\x10\x48\x89\x6c\x24\x18\x48\x89\x74\x24\x20\x57"),
        OBS(0x6641ea0,startScripts,scripts,"\x48\x89\x4c\x24\x08\x53\x55\x56\x57\x41\x54\x41\x55\x41\x56\x41"),
        OBS(0x6655be0,cellEvent,addCell,"\x48\x85\xd2\x0f\x84\xe1\x03\x00\x00\x48\x89\x5c\x24\x18\x57\x48"),
    };
    #undef OBS
    constexpr U count=sizeof(specs)/sizeof(specs[0]);
    MsprHook* links[count]{};
#ifdef KOMP_MOB_INPUT
    try { playback::live.manager.emplace(1,playback::maxMembers); }
    catch (...) { return 1; }
#endif
    if(!openTrace())return 1;
    if(api->subscribe(MSPR_EVENT_REF_PAIRED,pairEvent,nullptr,&paired)!=MSPR_OK)return 1;
    if(api->subscribe(MSPR_EVENT_TES_SAVE,playback::onSave,nullptr,&playback::loads)!=MSPR_OK){
        api->unsubscribe(paired);
        return 1;
    }
    U i=0;
    while(i<count && api->hookCreate(&specs[i],&links[i])==MSPR_OK)++i;
    if(i==count && api->hookInstall(links,i)==MSPR_OK){
        journal->installed=i;
        for(auto link:links){
            MsprHookInfo h{};
            h.size=sizeof(h);
            if(api->hookQuery(link,&h)!=MSPR_OK || h.chainActive!=1)record(91,nullptr);
        }
        return 0;
    }
    while(i)api->hookRelease(links[--i]);
    api->unsubscribe(playback::loads);
    api->unsubscribe(paired);
    return 1;
}
