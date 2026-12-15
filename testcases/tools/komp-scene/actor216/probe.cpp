#define NOMINMAX
#include <atomic>
#include <cmath>
#include <cstdio>
#include <cstring>
#include <LuaMadeSimple/LuaMadeSimple.hpp>
#include "msprsdk_rules.h"
#include "msprsdk_scene.h"

MSPR_MOD_MANIFEST("komp.actor.test", "KOMP actor check", "Krinik", 0, 1, 0);

namespace {
const MsprSdkApi* sdk;
MsprSubscription* sub{};
enum Stage {Idle,Writing,Waiting,Executing,Complete};
std::atomic<int> stage{Idle};
unsigned id{},desired{};
char reply[200]{};

void perform() {
    MsprSceneActor ref{};
    ref.formId=id;
    MsprActorValues values{};
    values.size=sizeof values;
    auto status=sdk->scene->actorValues(&ref,&values);
    if(status!=MSPR_OK || !values.tesRef || !(values.flags&MSPR_VALUES_CREATURE) ||
       (values.flags&(MSPR_VALUES_DEAD|MSPR_VALUES_PLAYER)) || values.formId!=id) {
        sprintf_s(reply,"no target %u",static_cast<unsigned>(status));
        return;
    }
    MsprActorValue hp{};
    hp.size=sizeof hp;
    auto actor=values.tesRef;
    auto rules=sdk->rules;
    status=rules->actorValue(actor,MSPR_AV_HEALTH,&hp);
    if(status!=MSPR_OK) {strcpy_s(reply,"no hp");return;}
    float changed=0;
    if(desired) {
        if(hp.current!=20 || hp.maximum!=20 || hp.scripts!=0) {strcpy_s(reply,"unexpected original");return;}
        status=rules->changeActorValue(actor,MSPR_AV_HEALTH,float(desired)-hp.maximum,MSPR_AV_KEEP,nullptr,&changed);
        if(status!=MSPR_OK) {sprintf_s(reply,"update failed %u",static_cast<unsigned>(status));return;}
        if(rules->actorValue(actor,MSPR_AV_HEALTH,&hp)!=MSPR_OK || sdk->scene->actorValues(&ref,&values)!=MSPR_OK) {
            strcpy_s(reply,"readback failed");return;
        }
    }
    sprintf_s(reply,"%08x current=%.1f max=%.1f scripts=%.1f damage=%.1f changed=%.1f scene=%.1f/%.1f level=%d",
        id,hp.current,hp.maximum,hp.scripts,hp.damage,changed,values.health,values.healthMax,values.level);
}
void step(void*,const MsprEvent*) {
    if(stage.load()!=Waiting)return;
    stage=Executing;
    perform();
    stage=Complete;
}
}
extern "C" __declspec(dllexport) int MsprSdkModInit(const MsprSdkApi* api,MsprMod*) {
    if(!MSPR_API_COMPATIBLE(api)||!api->scene||!api->rules||!MSPR_RULES_HAS(api->rules,changeActorValue))return 1;
    sdk=api;
    return api->subscribe(MSPR_EVENT_TES_TICK_END,step,nullptr,&sub)==MSPR_OK?0:1;
}
extern "C" __declspec(dllexport) int request(lua_State* state) {
    RC::LuaMadeSimple::Lua lua(state);
    if(!sdk||!sub||!lua.is_number())return 0;
    auto target=lua.get_number();
    if(!(target>=0xff000800 && target<=0xffffffff && std::floor(target)==target)||!lua.is_number())return 0;
    auto hp=lua.get_number();
    if(hp!=0 && hp!=84 && hp!=308)return 0;
    int expected=Idle;
    if(!stage.compare_exchange_strong(expected,Writing))return 0;
    id=static_cast<unsigned>(target);
    desired=static_cast<unsigned>(hp);
    stage=Waiting;
    lua.set_string("queued",6);
    return 1;
}
extern "C" __declspec(dllexport) int result(lua_State* state){
    RC::LuaMadeSimple::Lua lua(state);
    if(stage.load()!=Complete)return 0;
    lua.set_string(reply,strlen(reply));stage=Idle;return 1;
}
