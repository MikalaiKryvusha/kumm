// Isolated test of the actual DLL with recorded inputs from KUMM bug 203. No game process involved.
#define NOMINMAX
#include <windows.h>
#include <cassert>
#include <cstdio>
#include <cstdarg>
#include <cstring>
#include <thread>
#include <chrono>
#include <cmath>
#include "msprsdk_ue.h"
#include "msprsdk_scene.h"
#include "msprsdk_rules.h"
using U=uint32_t;
using namespace std::chrono_literals;
MsprRuleHandler rule{};
MsprEventHandler ev[32]{};
MsprGameThreadTask task{};
void* token{};
float speed=1.f;
U id=0xff000865, state=0, flags=6;
bool failWrite=false,failBinding=true,failPost=false;
int starts=0;
void logline(MsprMod*,const char* fmt,...){
    va_list ap;va_start(ap,fmt);vprintf(fmt,ap);va_end(ap);puts("");
}
void fire(U type) {
    MsprEvent e{};e.id=type;
    assert(ev[type]);ev[type](nullptr,&e);
}
void transfer() {auto f=task;task=nullptr;assert(f);f(token);}
void world(uint64_t seq,U phase) {
    MsprWorldChange w{sizeof w,phase,(MsprUObject*)4};
    MsprEvent e{};e.count=seq;e.data=&w;
    ev[MSPR_EVENT_WORLD](nullptr,&e);
}
void send(U phase,U number,U who=MSPR_RULE_WHO_ACTOR){
    MsprRuleDeed d{};
    d.head={sizeof d,MSPR_RULE_KILL,phase,who,0,0};
    d.target=(void*)2; d.actor=(void*)3; d.killId=number;
    const auto copy=d;
    rule(nullptr,&d.head);assert(std::memcmp(&copy,&d,sizeof d)==0);
}
int main(int argc,char** argv){
    assert(argc==2);
    auto dll=LoadLibraryA(argv[1]);assert(dll);
    auto init=reinterpret_cast<MsprSdkModInitFn>(GetProcAddress(dll,"MsprSdkModInit"));assert(init);
    MsprSdkApi a{};MsprRulesApi r{};MsprSceneApi s{};MsprUeApi u{};
    r.size=sizeof r;s.size=sizeof s;u.size=sizeof u;a.size=sizeof a;
    a.ue=&u;a.rules=&r;a.scene=&s;a.logf=logline;
    a.subscribe=[](U kind,MsprEventHandler f,void*,MsprSubscription** out)->MsprStatus{
        assert(!ev[kind]);ev[kind]=f;*out=(MsprSubscription*)(uintptr_t)kind;return MSPR_OK;};
    a.unsubscribe=[](MsprSubscription* sub)->MsprStatus{ev[(uintptr_t)sub]=nullptr;return MSPR_OK;};
    r.hook=[](U p,U f,MsprRuleHandler handler,void*,MsprRuleHook**)->MsprStatus{
        assert(p==MSPR_RULE_KILL && f==(MSPR_RULE_AFTER|MSPR_RULE_BEFORE|MSPR_RULE_PLAYER_ACTOR));rule=handler;return MSPR_OK;};
    r.actorTraits=[](void*,MsprActorTraits* t)->MsprStatus{t->flags=flags;t->formId=id;return MSPR_OK;};
    s.actorValues=[](const MsprSceneActor* ref,MsprActorValues* v)->MsprStatus{
        v->formId=ref->formId;v->lifeState=state;return MSPR_OK;};
    u.ready=[]()->MsprStatus{return failBinding?MSPR_E_NOT_READY:MSPR_OK;};
    u.weakMake=[](const MsprUObject*,MsprWeak* w)->MsprStatus{w->index=4;return MSPR_OK;};
    u.weakGet=[](const MsprWeak* w){return (MsprUObject*)(uintptr_t)w->index;};
    u.findClass=[](const char*,MsprUClass** c)->MsprStatus{*c=(MsprUClass*)1;return MSPR_OK;};
    u.defaultObjectOf=[](const MsprUClass*){return (MsprUObject*)1;};
    u.findFunction=[](const MsprUClass*,const char* name,MsprUFunction** f)->MsprStatus{
        *f=(MsprUFunction*)(uintptr_t)(name[0]=='G'?1:2);return MSPR_OK;};
    u.functionInfo=[](const MsprUFunction*,MsprFunctionInfo* info)->MsprStatus{
        info->parmsSize=12;info->numParms=2;info->returnValueOffset=8;return MSPR_OK;};
    u.callFunction=[](MsprUObject*,MsprUFunction* f,void* data,U size)->MsprStatus{
        assert(size==12);float* v=(float*)((char*)data+8);
        if((uintptr_t)f==1)*v=speed;
        else if(failWrite)return MSPR_E_STATE;
        else {speed=*v;starts+=speed==.1f;}
        return MSPR_OK;};
    u.runOnGameThread=[](MsprGameThreadTask f,void* p)->MsprStatus{
        if(failPost){ failPost=false; return MSPR_E_LIMIT; }
        task=f;token=p;return MSPR_OK;};
    a.version=38;assert(init(&a,nullptr)!=0);a.version=40;assert(!init(&a,nullptr));
    world(1,MSPR_WORLD_READY);failBinding=false;
    send(1,1,0);send(2,1,0);assert(!task && !ev[2]);
    send(1,2);fire(2);assert(!task); // no knockout
    state=6;send(1,3);assert(!task && !ev[2]); // already down
    state=0;send(1,4);state=6;fire(2);transfer();assert(speed==.1f && starts==1);
    fire(3);assert(speed==.1f);
    send(2,5);transfer();assert(starts==1);
    std::this_thread::sleep_for(710ms);failWrite=true;fire(3);assert(speed==.1f);
    failWrite=false;fire(3);assert(speed==1.f && !ev[3]);
    send(2,4);assert(!task); // old duplicate
    state=0;send(1,6);++id;send(1,7);state=6;failPost=true;fire(2);transfer();assert(starts==2);
    speed=.35f;std::this_thread::sleep_for(710ms);fire(3);assert(speed==.35f && !ev[3]);
    speed=1;send(2,8);world(1,MSPR_WORLD_LEFT);world(2,MSPR_WORLD_READY);transfer();assert(starts==2);
    flags=2;send(1,9);assert(!ev[2]);send(2,9);transfer();assert(starts==3);
    std::this_thread::sleep_for(710ms);fire(3);assert(speed==1.f);
    puts("PASS KO, recovery, death, non-player, overlap, duplicate, retry, competing speed, world switch");
}
