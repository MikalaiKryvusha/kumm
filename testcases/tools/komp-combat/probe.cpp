// CombatProbe: watches the rule points KrinikOblivionCombat and KrinikOblivionStealth change. A test tool, never part of a build.
//
// Mainspring calls handlers in the order they were hooked. This DLL is named to load before the module and hooks once at
// the start (it sees the game's number) and once more when the first world is ready (it sees what the module left).
// - Mirror: the module's detection formula with the game's own numbers has to give the game's own level, on every call.
// - MSPR/mods/CombatProbe_off beside the DLL (any file) puts the game's numbers back: the control without a restart.
// - HIT and TAKEN lines tell the health the game really took.
// - SEND and TOUCH: the two places an arrow's damage can come from, with the caller and the state of the arrow.
#define NOMINMAX
#include <windows.h>
#include <intrin.h>
#include <atomic>
#include <chrono>
#include <cmath>
#include <cstdint>
#include <string>
#include <unordered_map>
#include "msprsdk_ue.h"
#include "msprsdk_rules.h"
#include "msprsdk_scene.h"
#include "rules.hpp"

MSPR_MOD_MANIFEST("krinik.test.combatprobe", "CombatProbe", "Krinik", 1, 0, 0);

namespace {
using Clock = std::chrono::steady_clock;
const MsprSdkApi* sdk;
MsprMod* owner;
stealth::Numbers stock;           // the game's row before the module widens the reach
const float* live[12]{};         // the same settings as they are now: the formula reads them on every call
stealth::Ambient ambient;
std::atomic<bool> ready{false};

bool off() {   // the TES thread only
    static Clock::time_point next{};
    static bool now{};
    if (Clock::now() < next) return now;
    next = Clock::now() + std::chrono::milliseconds(400);
    char path[MAX_PATH];
    GetModuleFileNameA(nullptr, path, MAX_PATH);
    std::string file(path);
    file.resize(file.rfind('\\'));
    const bool there = GetFileAttributesA((file + "\\MSPR\\mods\\CombatProbe_off").c_str()) != INVALID_FILE_ATTRIBUTES;
    if (there != now) sdk->logf(owner, "CONTROL %s", there ? "the game's numbers are back" : "the module counts");
    return now = there;
}
template <class T> T& as(MsprRuleCall* c) { return *reinterpret_cast<T*>(c); }

// What the game brought, kept from the first handler to the last one of the same call.
float damage0, mult0, magnitude0;
int level0;

void damageFirst(void*, MsprRuleCall* c) { damage0 = as<MsprRuleHit>(c).damage; }
void damageLast(void*, MsprRuleCall* c) {
    auto& h = as<MsprRuleHit>(c);
    if (off()) h.damage = damage0;
    sdk->logf(owner, "DAMAGE hit %llu kind %u flags %03X game %.3f left %.3f", h.hitId, h.kind, h.hitFlags, damage0, h.damage);
}
void sneakFirst(void*, MsprRuleCall* c) { mult0 = as<MsprRuleHit>(c).sneakMult; }
void sneakLast(void*, MsprRuleCall* c) {
    auto& h = as<MsprRuleHit>(c);
    if (off()) h.sneakMult = mult0;
    sdk->logf(owner, "SNEAK hit %llu kind %u game x%.2f left x%.2f", h.hitId, h.kind, mult0, h.sneakMult);
}
void hitDone(void*, MsprRuleCall* c) {
    auto& h = as<MsprRuleHit>(c);
    sdk->logf(owner, "HIT hit %llu kind %u flags %03X sneak x%.2f armor %.1f draw %.2f damage %.3f taken %.3f", h.hitId, h.kind,
        h.hitFlags, h.sneakMult, h.armorRating, h.draw, h.damage, h.healthTaken);
}
std::string letters(uint32_t code) { return std::string(reinterpret_cast<const char*>(&code), 4); }
void effectFirst(void*, MsprRuleCall* c) { magnitude0 = as<MsprRuleEffect>(c).magnitude; }
void effectLast(void*, MsprRuleCall* c) {
    auto& e = as<MsprRuleEffect>(c);
    if (off()) e.magnitude = magnitude0;
    if (e.itemType == MSPR_MAGIC_ABILITY) return;
    sdk->logf(owner, "EFFECT cast %llu %s item %08X type %u range %u flags %02X shot %X game %.2f left %.2f for %.0f s", e.castId,
        letters(e.code).c_str(), e.itemFormId, e.itemType, e.range, e.effectFlags, e.shotFlags, magnitude0, e.magnitude, e.duration);
}
void effectTook(void*, MsprRuleCall* c) {
    auto& e = as<MsprRuleEffect>(c);
    struct Sum { float health; Clock::time_point said; };
    static std::unordered_map<const void*, Sum> sums;
    if (sums.size() > 256) sums.clear();
    auto& s = sums[e.effect];
    if (!e.duration) s = {};   // an effect at once may reuse the address of an ended one
    s.health += e.healthDamage;
    if (e.duration > 0 && Clock::now() - s.said < std::chrono::milliseconds(500)) return;
    s.said = Clock::now();
    sdk->logf(owner, "TAKEN %s item %08X effect %p so far %.3f of %.2f for %.0f s", letters(e.code).c_str(), e.itemFormId, e.effect,
        s.health, e.magnitude, e.duration);
}
void detectionFirst(void*, MsprRuleCall* c) { level0 = as<MsprRuleDetection>(c).level; }
void detectionLast(void*, MsprRuleCall* c) {
    auto& d = as<MsprRuleDetection>(c);
    const int ours = d.level;
    if (!ready.load(std::memory_order_acquire)) return;
    const auto is = [&](uint32_t f) { return int((d.detectFlags & f) != 0); };
    const stealth::Pair pair{d.distance, d.observerSneak, d.targetSneak, d.lightValue, d.chameleon, d.blindness, d.boots,
        d.visibility != 0, is(MSPR_DETECT_MOVING), is(MSPR_DETECT_SNEAKING), is(MSPR_DETECT_RUNNING),
        is(MSPR_DETECT_IN_COMBAT), is(MSPR_DETECT_ATTACK), is(MSPR_DETECT_UNDERWATER), is(MSPR_DETECT_SLEEPING),
        is(MSPR_DETECT_OUTSIDE)};
    static unsigned calls{}, wrong{};
    static uint32_t flags{~0u};
    static Clock::time_point said{};
    stealth::Numbers now;
    for (int i = 0; i < 12; ++i) reinterpret_cast<float*>(&now)[i] = *live[i];
    const int mirror = stealth::detectionLevel(now, ambient, pair);
    const int plain = stealth::noticed(stock, ambient, pair, is(MSPR_DETECT_FRESH));   // the game without the module
    if (off()) d.level = plain;
    ++calls;
    if (mirror != level0 && ++wrong <= 30)
        sdk->logf(owner, "MIRROR WRONG game %d ours %d flags %05X distance %.2f way %.5f light %d boots %d", level0, mirror,
            d.detectFlags, d.distance, d.way, d.lightValue, d.boots);
    if (!(c->who & MSPR_RULE_WHO_TARGET)) {   // pairs without the hero: counted, not written down one by one
        static unsigned others{}, moved{};
        ++others;
        if (ours != plain) ++moved;
        if (others % 2000 == 0)
            sdk->logf(owner, "OTHERS %u pairs, %u with another level than the game has, mirror wrong %u", others, moved, wrong);
        return;
    }
    if (d.detectFlags == flags && Clock::now() - said < std::chrono::seconds(1)) return;
    flags = d.detectFlags;
    said = Clock::now();
    sdk->logf(owner, "PAIR %08X flags %05X distance %.0f light %d boots %d sight %u chameleon %d Sneak %d against %d "
        "parts sound %.1f light %.1f skill %.1f game %d ours %d (calls %u, mirror wrong %u)", d.observerFormId, d.detectFlags, d.distance,
        d.lightValue, d.boots, d.visibility, d.chameleon, d.targetSneak, d.observerSneak, d.sound, d.light, d.skill, plain, ours,
        calls, wrong);
}

// Steam 1.512.105.0 only, the addresses of combat.cpp. Hooked last, so these two are called first and see the game's caller.
using Send = void (*)(MsprUObject*, MsprUObject*, MsprUObject*);
using Touch = void (*)(char*, const float*, const float*, void*);
Send send;
Touch touch;
void onSend(MsprUObject* attacker, MsprUObject* target, MsprUObject* arrow) {
    const auto from = reinterpret_cast<uintptr_t>(_ReturnAddress()) - sdk->gameBase;
    MsprSceneActor who{};
    const auto status = attacker ? sdk->scene->actorOf(attacker, &who) : MSPR_E_ARGS;
    sdk->logf(owner, "SEND from %llX shooter %s player %d", from, sdk->statusName(status), (who.flags & MSPR_ACTOR_PLAYER) != 0);
    send(attacker, target, arrow);
}
void onTouch(char* arrow, const float* point, const float* normal, void* target) {
    const bool player = *reinterpret_cast<void**>(arrow + 0x168) == *reinterpret_cast<void**>(sdk->gameBase + 0x941F708);
    sdk->logf(owner, "TOUCH from %llX state %u player %d", reinterpret_cast<uintptr_t>(_ReturnAddress()) - sdk->gameBase,
        *reinterpret_cast<uint32_t*>(arrow + 0x150), player);
    touch(arrow, point, normal, target);
}
void watchSources() {
    static constexpr uint8_t SEND[] = {0x48,0x89,0x5c,0x24,0x08,0x48,0x89,0x6c,0x24,0x10,0x48,0x89,0x74,0x24,0x18},
        TOUCH[] = {0x40,0x55,0x53,0x56,0x41,0x54,0x41,0x55,0x41,0x56,0x41,0x57,0x48,0x8d,0xac,0x24,0x70,0xfe,0xff,0xff};
    MsprHookSpec specs[2]{};
    for (auto& s : specs) s.size = sizeof s;
    specs[0].name = "probe: send"; specs[1].name = "probe: touch";
    specs[0].target = reinterpret_cast<void*>(sdk->gameBase + 0x48652E0);
    specs[1].target = reinterpret_cast<void*>(sdk->gameBase + 0x6665690);
    specs[0].detour = reinterpret_cast<void*>(&onSend); specs[1].detour = reinterpret_cast<void*>(&onTouch);
    specs[0].original = reinterpret_cast<void**>(&send); specs[1].original = reinterpret_cast<void**>(&touch);
    specs[0].expected = SEND; specs[0].expectedSize = sizeof SEND;
    specs[1].expected = TOUCH; specs[1].expectedSize = sizeof TOUCH;
    MsprHook* hooks[2]{};
    auto status = sdk->hookCreate(&specs[0], &hooks[0]);
    if (status == MSPR_OK) status = sdk->hookCreate(&specs[1], &hooks[1]);
    if (status == MSPR_OK) status = sdk->hookInstall(hooks, 2);
    sdk->logf(owner, "SOURCES %s", sdk->statusName(status));
}

void hook(uint32_t point, uint32_t flags, MsprRuleHandler handler) {
    MsprRuleHook* h{};
    const auto status = sdk->rules->hook(point, flags, handler, nullptr, &h);
    if (status != MSPR_OK) sdk->logf(owner, "point %u refused: %s", point, sdk->statusName(status));
}
void world(void*, const MsprEvent* event) {   // the Unreal thread
    const auto* change = static_cast<const MsprWorldChange*>(event->data);
    if (!change || change->phase != MSPR_WORLD_READY || ready.load()) return;
    static bool sources{};
    if (!sources) { sources = true; watchSources(); }
    MsprUClass* cls{};
    auto* ue = sdk->ue;
    if (ue->findClass("/Script/UE5AltarPairing.VOblivionInitialSettings", &cls) != MSPR_OK || !cls) return;
    auto* settings = ue->defaultObjectOf(cls);
    int row = 0;
    const auto read = [&](const char* name) {
        MsprFProperty* p{};
        float v = NAN;
        MsprPropertyInfo info{};
        info.size = sizeof info;
        if (ue->findProperty(reinterpret_cast<MsprUStruct*>(cls), name, &p) == MSPR_OK && p) ue->readProperty(settings, p, 0, &v, 4);
        if (row < 12 && p && ue->propertyInfo(p, &info) == MSPR_OK)
            live[row++] = reinterpret_cast<const float*>(reinterpret_cast<const char*>(settings) + info.offset);
        sdk->logf(owner, "SETTING %s %.4f", name, v);
        return v;
    };
    stock = {read("SneakBaseValue"), read("SneakBootWeightBase"), read("SneakBootWeightMult"), read("SneakMaxDistance"),
        read("SneakExteriorDistanceMult"), read("SneakRunningMult"), read("SneakSkillMult"), read("SneakSoundLosMult"),
        read("SneakTargetInCombatBonus"), read("SneakLightMult"), read("SneakSleepBonus"), read("SneakTargetAttackBonus")};
    ambient = {{read("DefaultNonSneakingSoundMult"), read("NoviceSneakSoundsMult"), read("ApprenticeSneakSoundsMult"),
        read("JourneymanSneakSoundsMult"), read("ExpertSneakSoundsMult"), read("MasterSneakSoundsMult")},
        read("DetectionSneakLightMod"), read("SneakSwimmingLightMult")};
    if (row != 12) { sdk->logf(owner, "settings not found, no mirror"); return; }
    read("SneakNoticedMin"); read("SneakLostMin"); read("SneakUnseenMin"); read("SneakSeenMin"); read("MinimalDetectionValue");
    hook(MSPR_RULE_DAMAGE, MSPR_RULE_BEFORE | MSPR_RULE_PLAYER_ACTOR, damageLast);
    hook(MSPR_RULE_SNEAK_ATTACK, MSPR_RULE_BEFORE | MSPR_RULE_PLAYER_ACTOR, sneakLast);
    hook(MSPR_RULE_EFFECT, MSPR_RULE_BEFORE | MSPR_RULE_PLAYER_ACTOR, effectLast);
    hook(MSPR_RULE_DETECTION, MSPR_RULE_BEFORE, detectionLast);
    hook(MSPR_RULE_HIT, MSPR_RULE_AFTER | MSPR_RULE_PLAYER_ACTOR, hitDone);
    hook(MSPR_RULE_EFFECT_HEALTH_DAMAGE, MSPR_RULE_AFTER | MSPR_RULE_PLAYER_ACTOR, effectTook);
    ready.store(true, std::memory_order_release);
}
}  // namespace

MSPR_MOD_EXPORT int MsprSdkModInit(const MsprSdkApi* api, MsprMod* self) {
    if (!MSPR_API_COMPATIBLE(api)) return 1;
    sdk = api;
    owner = self;
    static MsprSubscription* worlds;
    api->subscribe(MSPR_EVENT_WORLD, world, nullptr, &worlds);
    hook(MSPR_RULE_DAMAGE, MSPR_RULE_BEFORE | MSPR_RULE_PLAYER_ACTOR, damageFirst);
    hook(MSPR_RULE_SNEAK_ATTACK, MSPR_RULE_BEFORE | MSPR_RULE_PLAYER_ACTOR, sneakFirst);
    hook(MSPR_RULE_EFFECT, MSPR_RULE_BEFORE | MSPR_RULE_PLAYER_ACTOR, effectFirst);
    hook(MSPR_RULE_DETECTION, MSPR_RULE_BEFORE, detectionFirst);
    api->logf(self, "CombatProbe is watching");
    return 0;
}
