// Case 272, a probe and never a part of the pack. OBSE64, Steam 1.512.105.0 only. [NOT-TESTED in the game]
//
// Question: is a creature that the ordinary factory makes from a record of its own a complete creature, and is it the
// same one after a cold start? The console command CreateFullActorCopy does the whole recipe. The probe changes the
// copy between the native copying and the factory, reads the creature in the call that made it, and gives the Unreal
// record the looks of the species. Plan NEW_native_birth.md.
// Case 273: the prepared items of that creature go in at the step where the factory rolls the lists of its base, before it
// enters the cell, by the two calls the game itself makes there.
//
// Case 274: the same for every member of a group the game itself makes at a point of the world. The level comes from the hero,
// the level of each thing from the creature, one throw of 0 to 99 each. What a list gives at that level the game decides itself.
//
// Seven calls get new targets, all others stay. When one of them is not the known call, nothing is changed.
#define WIN32_LEAN_AND_MEAN
#define NOMINMAX
#include <windows.h>
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <iterator>
#include <mutex>
#include <random>

#define NAME "KompNative272"

namespace {
using U = std::uint32_t;
using Byte = unsigned char;
constexpr U retail = 0x12000690, obse022 = 0x12000660;
struct VersionData {
    U format, version;
    char name[256], author[256];
    U addresses, structures, games[16], minimum, nonBreaking, breaking;
    Byte reserved[512];
};
static_assert(sizeof(VersionData) == 0x45c);
struct Runtime { U extender, game, editor, isEditor; };

Byte* game{};
HANDLE logFile{};
template <class F> F at(U rva) { return reinterpret_cast<F>(game + rva); }
template <class T> T& field(void* object, U offset) { return *reinterpret_cast<T*>(static_cast<Byte*>(object) + offset); }

void line(const char* format, ...) {
    if (!logFile) return;
    char text[600];
    SYSTEMTIME now{};
    GetLocalTime(&now);
    int size = snprintf(text, sizeof text, "%02d:%02d:%02d.%03d ", now.wHour, now.wMinute, now.wSecond, now.wMilliseconds);
    va_list arguments;
    va_start(arguments, format);
    size += vsnprintf(text + size, sizeof text - size - 2, format, arguments);
    va_end(arguments);
    size = std::min<int>(size, sizeof text - 3);
    text[size++] = '\r';
    text[size++] = '\n';
    DWORD written{};
    WriteFile(logFile, text, static_cast<DWORD>(size), &written, nullptr);
}

// ---- the record of a creature in the old core --------------------------------------------------------------------
constexpr Byte creatureKind = 0x24;
constexpr U idOf = 0x10, kindOf = 8, flags = 0x50, level = 0x5a, lowest = 0x5c, highest = 0x5e;
constexpr U magicka = 0x54, fatigue = 0x56, health = 0xf0, attributes = 0x100, attack = 0x1b0, sounds = 0x1e0, skills = 0x1e9;
constexpr U scaledByHero = 0x80, ownSounds = 0x100;
constexpr U ai = 0xc0, animations = 0x108, script = 0x168, attackPart = 0x1a8;
constexpr U wolf = 0x6e912, goblin = 0x1fcb3;  // CreatureGoblin3Berserker: level 8, a weapon and a shield from lists

// What a life carries. The items of a wolf are none, the ones of the goblin differ by its level.
struct Gift { U form, count; };
constexpr Gift gifts[2][3]{{{0x229bb, 1}, {0x25058, 1}, {0xf, 9}},    // steel mace, leather shield, gold
                           {{0x35dd4, 1}, {0x3634a, 1}, {0xf, 37}}};  // dwarven war axe, dwarven shield, gold

// Which species a personal record comes from. Written on the TES thread before Unreal hears of the record.
// gift: 0 and 1 the fixed things above, none for a bare record, tables for the lists of the species.
constexpr int none = -1, tables = -2;
struct Pair { U record, species; int gift; };
std::array<Pair, 1024> pairs{};
std::size_t used{};
std::mutex gate;
void remember(U record, U species, int gift = none) {
    std::scoped_lock lock(gate);
    for (std::size_t i = 0; i < used; ++i) if (pairs[i].record == record) { pairs[i] = {record, species, gift}; return; }
    if (used < pairs.size()) pairs[used++] = {record, species, gift};
}
int giftOf(U record) {
    std::scoped_lock lock(gate);
    for (std::size_t i = 0; i < used; ++i) if (pairs[i].record == record) return pairs[i].gift;
    return none;
}
U speciesOf(U record) {
    std::scoped_lock lock(gate);
    for (std::size_t i = 0; i < used; ++i) if (pairs[i].record == record) return pairs[i].species;
    return 0;
}

// The parts the native copy leaves out and the save does not keep, through the native method of each part.
void complete(Byte* record, Byte* species) {
    for (U part : {ai, animations, script}) {
        const auto table = field<void**>(record, part);
        reinterpret_cast<void (*)(void*, void*)>(table[2])(record + part, species + part);
    }
}
// The save writes the number of the creature whose sounds are used. So the record remembers its species by itself.
void soundsLike(Byte* record, Byte* species) {
    if (field<U>(record, flags) & ownSounds) {
        if (const auto own = field<void*>(record, sounds)) {
            at<void (*)(void*)>(0x69927a0)(own);
            at<void (*)(void*, std::size_t)>(0xd989c0)(own, 0x50);
        }
        field<U>(record, flags) &= ~ownSounds;
    }
    field<void*>(record, sounds) = species;
}

// Unliminium 3.6 and 6.1, childLevel of encounter.hpp: the parent's level times a throw of 0 to 99, by 80, rounded up, at least 1.
int childLevel(int parent, int face) { return std::max(1, (parent * face + 79) / 80); }
int face() {
    static std::mt19937_64 dice{[] { LARGE_INTEGER t{}; QueryPerformanceCounter(&t); return static_cast<std::uint64_t>(t.QuadPart); }()};
    return std::uniform_int_distribution<int>(0, 99)(dice);
}

constexpr int wanted[]{9, 37};
std::size_t turn{};
void write(Byte* record, Byte* species, int l) {
    const int hp = field<std::uint16_t>(species, health), ft = field<std::uint16_t>(species, fatigue);
    // The growth of mob_init.hpp from the level the species has in its own record. Written as final values.
    const bool automatic = field<U>(species, flags) & scaledByHero;
    const int anchor = automatic ? 1 : std::max<int>(1, field<std::int16_t>(species, level)), more = l - (automatic ? 0 : anchor);
    field<U>(record, flags) &= ~scaledByHero;
    field<std::int16_t>(record, level) = static_cast<std::int16_t>(l);
    field<std::uint16_t>(record, lowest) = field<std::uint16_t>(record, highest) = 0;
    field<std::uint16_t>(record, health) = static_cast<std::uint16_t>(hp * (2 * l + 3) / (2 * anchor + 3));
    field<std::uint16_t>(record, fatigue) = static_cast<std::uint16_t>(ft * (3 * l + 17) / (3 * anchor + 17));
    field<std::uint16_t>(record, magicka) = field<std::uint16_t>(species, magicka);
    std::memcpy(record + attributes, species + attributes, 8);
    for (U i = 0; i < 3; ++i) record[skills + i] = static_cast<Byte>(std::clamp(species[skills + i] + 2 * more, 0, 255));
    const int hit = field<std::uint16_t>(species, attack);
    field<std::uint16_t>(record, attack) = static_cast<std::uint16_t>(hit ? std::max(1, hit + more) : 0);
}
void show(const char* what, Byte* r) {
    line("%s record %08x level %d (%u to %u) flags %x health %u fatigue %u attack %u skills %u %u %u sounds of %08x", what,
         field<U>(r, idOf), field<std::int16_t>(r, level), field<std::uint16_t>(r, lowest), field<std::uint16_t>(r, highest),
         field<U>(r, flags), field<std::uint16_t>(r, health), field<std::uint16_t>(r, fatigue), field<std::uint16_t>(r, attack),
         r[skills], r[skills + 1], r[skills + 2],
         field<U>(r, flags) & ownSounds || !field<Byte*>(r, sounds) ? 0 : field<U>(field<Byte*>(r, sounds), idOf));
}

using Announce = void (*)(void*, Byte*);
// Birth: stands in for the message to Unreal, the last step before the factory.
void born(void* source, Byte* record) {
    if (record && record[kindOf] == creatureKind && source) {
        const auto species = (*reinterpret_cast<Byte* (***)(void*)>(source))[0x310 / 8](source);
        const U kind = species ? field<U>(species, idOf) : 0;
        if (kind == wolf || kind == goblin) {
            complete(record, species);
            soundsLike(record, species);
            const int pair = static_cast<int>(turn++ % std::size(wanted));
            show("species", species);  // what the game holds now, whatever plugin or module has written it
            write(record, species, wanted[pair]);
            remember(field<U>(record, idOf), kind, kind == goblin ? pair : none);
            show("born", record);
        }
    }
    at<Announce>(0x66b01f0)(source, record);
}
// Loading: the same message for every record the save holds.
void loaded(void* source, Byte* record) {
    if (record && record[kindOf] == creatureKind && field<U>(record, idOf) >= 0xff000000) {
        const auto species = field<U>(record, flags) & ownSounds ? nullptr : field<Byte*>(record, sounds);
        if (species && species[kindOf] == creatureKind) {
            complete(record, species);
            remember(field<U>(record, idOf), field<U>(species, idOf));
        }
        show("loaded", record);
    }
    at<Announce>(0x66b01f0)(source, record);
}
// The rows of the species, one bag each. A list is rolled by the game at the level of that find, everything else is given as it stands.
// An open row gives something: a list without a chance of nothing that stays empty, because a list inside it starts higher, is asked
// again one level higher, up to the level of the creature.
void fromTables(Byte* changes, Byte* owner, Byte* base) {
    const auto species = at<Byte* (*)(U)>(0x66114b0)(speciesOf(field<U>(base, idOf)));
    if (!species) return;
    struct Row { std::int32_t count; Byte* form; };
    struct Node { Row* row; Node* next; };
    const int creature = field<std::int16_t>(base, level);
    int number = 0;
    for (auto node = &field<Node>(species, 0x88); node && node->row && number < 64; node = node->next, ++number) {
        const auto form = node->row->form;
        const int count = std::abs(node->row->count);
        if (!form || !count) continue;
        alignas(16) Byte bag[0x20];
        at<void (*)(void*)>(0x67dd220)(bag);
        const auto empty = [&] { return !field<void*>(bag, 0x10) && !field<void*>(bag, 0x18); };
        int thrown = -1, own = 0;
        if (form[kindOf] == 0x2b) {
            thrown = face();
            own = childLevel(creature, thrown);
            const Byte chanceOfNothing = form[0x48 + 0x18];
            do at<void (*)(void*, std::int16_t, std::uint16_t, void*)>(0x68b5ed0)(form + 0x48, static_cast<std::int16_t>(own), static_cast<std::uint16_t>(count), bag);
            while (empty() && !chanceOfNothing && own++ < creature);
        } else {
            at<void (*)(void*, void*, int, int)>(0x67dda50)(bag, form, count, 0);
        }
        if (!empty()) at<void (*)(void*, int, void*)>(0x67dd960)(bag, number, changes);
        line("  row %d form %08x kind %02x throw %d level %d gives %s", number, field<U>(form, idOf), form[kindOf], thrown, own, empty() ? "nothing" : "things");
        at<void (*)(void*)>(0x67dd240)(bag);
    }
    line("given ref %08x record %08x level %d rows of %08x: %d", field<U>(owner, idOf), field<U>(base, idOf), creature, field<U>(species, idOf), number);
}
// The items. The factory asks here for the leveled lists of the base, 6627FBA, before the creature enters the cell. The record of
// ours has an empty container, so nothing is rolled, and the prepared things go in the way a rolled one does: a bag, one thing,
// a number of its own, handed over by 67DD960.
void filled(Byte* changes) {
    at<void (*)(void*)>(0x6641ac0)(changes);
    const auto owner = field<Byte*>(changes, 8);
    if (!owner) return;
    const auto base = (*reinterpret_cast<Byte* (***)(void*)>(owner))[0x310 / 8](owner);
    const int gift = base && base[kindOf] == creatureKind ? giftOf(field<U>(base, idOf)) : none;
    if (gift == tables) return fromTables(changes, owner, base);
    if (gift < 0) return;
    int number = 0;
    for (const auto& one : gifts[gift]) {
        const auto form = at<void* (*)(U)>(0x66114b0)(one.form);
        if (!form) { line("no form %08x", one.form); continue; }
        alignas(16) Byte bag[0x20];
        at<void (*)(void*)>(0x67dd220)(bag);
        at<void (*)(void*, void*, int, int)>(0x67dda50)(bag, form, static_cast<int>(one.count), 0);
        at<void (*)(void*, int, void*)>(0x67dd960)(bag, number++, changes);
        at<void (*)(void*)>(0x67dd240)(bag);
    }
    line("given ref %08x record %08x things %d", field<U>(owner, idOf), field<U>(base, idOf), number);
}
// The console command goes on after the factory and copies everything the source actor holds, its rolled things and the lists of its
// species, into the new one (6A0934F). Run i1 of 23 December showed it: nine rows in the pockets instead of three. The generator has no
// source actor, so a creature that got its things from us is left alone here. Runs once per console command.
void sourceThings(void* changes, void* source, Byte* target) {
    const auto base = target ? (*reinterpret_cast<Byte* (***)(void*)>(target))[0x310 / 8](target) : nullptr;
    if (base && base[kindOf] == creatureKind && giftOf(field<U>(base, idOf)) >= 0) {
        line("things of the source kept away from ref %08x", field<U>(target, idOf));
        return;
    }
    at<void (*)(void*, void*, void*)>(0x6639500)(changes, source, target);
}
// What the reference holds: rows of a form (+10), a count (+8) and the lists of its single things (+0).
void held(const char* when, Byte* actor) {
    const auto container = at<void* (*)(void*)>(0x6580a20)(actor);
    const auto changes = container ? at<Byte* (*)(void*, void*)>(0x663d620)(actor, container) : nullptr;
    struct Node { Byte* row; Node* next; };
    int rows = 0;
    for (auto node = changes ? field<Node*>(changes, 0) : nullptr; node && node->row && rows < 24; node = node->next, ++rows)
        line("%s ref %08x holds %08x x%d", when, field<U>(actor, idOf), field<U>(field<Byte*>(node->row, 0x10), idOf), field<std::int32_t>(node->row, 8));
    line("%s ref %08x rows %d", when, field<U>(actor, idOf), rows);
}
// The factory. The first reading is taken before anybody else can see the creature through this call.
using Factory = Byte* (*)(void*, Byte*, void*, void*, void*, void*, void*);
Byte* made(void* handler, Byte* base, void* a, void* b, void* c, void* d, void* e) {
    const auto actor = at<Factory>(0x6627c60)(handler, base, a, b, c, d, e);
    if (!actor) { line("factory gave nothing for %08x", field<U>(base, idOf)); return actor; }
    const auto value = [&](int which) { return at<int (*)(void*, int)>(0x666d180)(actor, which); };
    line("first reading ref %08x record %08x level %d health %d fatigue %d combat %d magic %d stealth %d aggression %d", field<U>(actor, idOf),
         field<U>(base, idOf), at<std::int16_t (*)(void*)>(0x65b1630)(actor), value(8), value(10), value(12), value(19), value(26), value(33));
    if (giftOf(field<U>(base, idOf)) != none) held("first reading", actor);
    return actor;
}

// A member of a group. The game has rolled the list of the point and calls the factory once for every head, 693E83D. The head gets a
// record of its own first, by the calls of CreateFullActorCopy (6A091D8). Creatures of quests stay what they are: a script, essential.
bool plain(Byte* base) {
    return base && base[kindOf] == creatureKind && field<U>(base, idOf) < 0xff000000 && !field<void*>(base, script + 8) && !(field<U>(base, flags) & 2);
}
Byte* member(void* handler, Byte* species, void* a, void* b, void* c, void* d, void* e) {
    const auto stock = at<Factory>(0x6627c60);
    if (e || !plain(species)) return stock(handler, species, a, b, c, d, e);
    const auto record = at<Byte* (*)(Byte)>(0x66270e0)(creatureKind);
    if (!record || record[kindOf] != creatureKind) { line("no new record for %08x", field<U>(species, idOf)); return stock(handler, species, a, b, c, d, e); }
    (*reinterpret_cast<void (***)(void*, void*)>(record))[0x168 / 8](record, species);
    complete(record, species);
    soundsLike(record, species);
    show("species", species);
    const auto hero = field<Byte*>(game, 0x941f708);
    const int parent = hero ? at<std::int16_t (*)(void*)>(0x65b1630)(hero) : 1, thrown = face();
    write(record, species, childLevel(std::max(1, parent), thrown));
    remember(field<U>(record, idOf), field<U>(species, idOf), tables);
    line("member of a group: species %08x hero %d throw %d", field<U>(species, idOf), parent, thrown);
    show("born", record);
    at<Announce>(0x66b01f0)(nullptr, record);
    const auto actor = made(handler, record, a, b, c, d, e);
    if (!actor) {
        (*reinterpret_cast<void* (***)(void*, int)>(record))[0x20 / 8](record, 1);
        return nullptr;
    }
    at<void (*)(void*, void*)>(0x6622dd0)(field<void*>(game, 0x9480018), record);
    at<void (*)(void*, void*)>(0x6703220)(field<void*>(game, 0x9482e80), record);
    return actor;
}

// ---- the record of a creature in Unreal --------------------------------------------------------------------------
struct SoftLink { std::uint64_t weak; std::uint64_t package, asset; void* rest; std::int32_t length, room; };
static_assert(sizeof(SoftLink) == 0x28);
constexpr U links[]{0x50, 0x78, 0x1a8, 0x1d0, 0x1f8};  // Blueprint, BlueprintClass, Skeleton, NewMesh, AnimBlueprint

void entered(void* registry, Byte* object) {
    const auto id = static_cast<U>(field<std::int64_t>(object, 0x28));
    if (const U species = speciesOf(id)) {
        const auto source = at<Byte* (*)(void*, U)>(0x47b2910)(registry, species);
        int copied = 0;
        if (source && source != object && field<void*>(source, 0x10) == field<void*>(object, 0x10)) {  // the same UClass
            for (const U link : links) {
                const auto& from = field<SoftLink>(source, link);
                if (from.length || field<SoftLink>(object, link).length) continue;  // a text of its own is not ours to share
                std::memcpy(object + link, &from, sizeof from);
                ++copied;
            }
        }
        line("unreal record %08x species %08x source %s links %d", id, species, source ? "found" : "missing", copied);
    }
    at<void (*)(void*, Byte*)>(0x47ad2a0)(registry, object);
}

// ---- connection --------------------------------------------------------------------------------------------------
struct Call { U place, before; void* after; };
const Call calls[]{
    {0x6a092a1, 0x66b01f0, reinterpret_cast<void*>(&born)},
    {0x6a092ec, 0x6627c60, reinterpret_cast<void*>(&made)},
    {0x6a0934f, 0x6639500, reinterpret_cast<void*>(&sourceThings)},
    {0x670f3c4, 0x66b01f0, reinterpret_cast<void*>(&loaded)},
    {0x475ccca, 0x47ad2a0, reinterpret_cast<void*>(&entered)},
    {0x6627fba, 0x6641ac0, reinterpret_cast<void*>(&filled)},
    {0x693e83d, 0x6627c60, reinterpret_cast<void*>(&member)},
};

bool put(Byte* place, const void* bytes, std::size_t size) {
    DWORD before{}, ignored{};
    if (!VirtualProtect(place, size, PAGE_EXECUTE_READWRITE, &before)) return false;
    std::memcpy(place, bytes, size);
    FlushInstructionCache(GetCurrentProcess(), place, size);
    VirtualProtect(place, size, before, &ignored);
    return true;
}

// 0 when connected, otherwise the first address that is not the known game. Then nothing has changed.
U install(Byte* image, std::size_t size) {
    for (const auto& call : calls) {
        std::int32_t distance{};
        std::memcpy(&distance, image + call.place + 1, sizeof distance);
        if (image[call.place] != 0xe8 || call.place + 5 + distance != call.before) return call.place;
    }
    // A small board for the jumps, near enough for a call of the game.
    Byte* board = nullptr;
    for (std::size_t step = 1; step < 4096 && !board; ++step)
        board = static_cast<Byte*>(VirtualAlloc(image + ((size + 0xffff) & ~std::size_t{0xffff}) + step * 0x10000, 4096,
                                                MEM_RESERVE | MEM_COMMIT, PAGE_READWRITE));
    if (!board) return 1;
    game = image;
    for (std::size_t i = 0; i < std::size(calls); ++i) {
        const Byte code[6]{0xff, 0x25};
        std::memcpy(board + i * 16, code, sizeof code);
        std::memcpy(board + i * 16 + sizeof code, &calls[i].after, sizeof(void*));
    }
    DWORD ignored{};
    if (!VirtualProtect(board, 4096, PAGE_EXECUTE_READ, &ignored)) return 2;
    for (std::size_t i = 0; i < std::size(calls); ++i) {
        const auto distance = static_cast<std::int32_t>(board + i * 16 - (image + calls[i].place + 5));
        if (put(image + calls[i].place + 1, &distance, sizeof distance)) continue;
        while (i--) {
            const auto old = static_cast<std::int32_t>(calls[i].before - (calls[i].place + 5));
            put(image + calls[i].place + 1, &old, sizeof old);
        }
        return 3;
    }
    return 0;
}

void openLog() {
    HMODULE self{};
    wchar_t path[1024];
    if (!GetModuleHandleExW(GET_MODULE_HANDLE_EX_FLAG_FROM_ADDRESS | GET_MODULE_HANDLE_EX_FLAG_UNCHANGED_REFCOUNT,
                            reinterpret_cast<const wchar_t*>(&openLog), &self)) return;
    const DWORD size = GetModuleFileNameW(self, path, static_cast<DWORD>(std::size(path)));
    if (size < 4 || size >= std::size(path)) return;
    std::memcpy(path + size - 3, L"log", 3 * sizeof(wchar_t));
    const auto file = CreateFileW(path, GENERIC_WRITE, FILE_SHARE_READ, nullptr, CREATE_ALWAYS, FILE_ATTRIBUTE_NORMAL, nullptr);
    if (file != INVALID_HANDLE_VALUE) logFile = file;
}
}

#ifdef KOMP_FIXTURE
// A private copy of the image, no game. Returns the first unknown address or 0, and shows the arithmetic of a level.
extern "C" __declspec(dllexport) U testInstall(Byte* image, std::size_t size) { return install(image, size); }
extern "C" __declspec(dllexport) void testWrite(Byte* record, Byte* species) { write(record, species, wanted[turn++ % std::size(wanted)]); }
extern "C" __declspec(dllexport) int testChild(int parent, int thrown) { return childLevel(parent, thrown); }
#endif

extern "C" __declspec(dllexport) const VersionData OBSEPlugin_Version{
    1, 1, NAME, "Krinik", 2, 0, {retail, obse022}, 0, 0, 0, {}
};
extern "C" __declspec(dllexport) bool OBSEPlugin_Load(const Runtime* runtime) {
    if (!runtime || runtime->isEditor || (runtime->game != retail && runtime->game != obse022)) return false;
    const auto image = reinterpret_cast<Byte*>(GetModuleHandleW(nullptr));
    if (!image) return false;
    const auto nt = reinterpret_cast<const IMAGE_NT_HEADERS64*>(image + reinterpret_cast<const IMAGE_DOS_HEADER*>(image)->e_lfanew);
    if (nt->FileHeader.TimeDateStamp != 0xf19077a4 || nt->OptionalHeader.SizeOfImage != 0x9e1e000) return false;
    openLog();
    const U failed = install(image, nt->OptionalHeader.SizeOfImage);
    line(failed ? NAME " off, unknown code at exe+%X" : NAME " on", failed);
    return !failed;
}
