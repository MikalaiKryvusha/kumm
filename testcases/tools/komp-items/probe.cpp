// KompItems, a probe for a measurement, never a part of the pack. Plan 184, step 2, cases M1 to M4 of TC_komp_items.md.
// OBSE64, Steam 1.512.105.0 only. [NOT-TESTED in the game]
//
// Question 1: does a single weapon keep fields of its own? The fields are the variables of a script. The probe borrows a
// script of the game that has two variables and no line of work, SEPykeScript 00091B4D, and enters it at every weapon and
// armour without a script, in memory only. A thing out of a list gets its fields at birth, 67DDA01.
// Question 2: what does the walk of the game over these scripts cost in a frame? Both calls of 6647F90 that matter are timed.
// Question 3: what do 1000 and 10 000 records of weapons cost? They are made by the recipe of the altar, 67A6B1B to 67A6BF9.
//
// Orders come as lines of KompItems.cmd beside the plugin, a helper thread reads the file when it changes, the work is done in
// the thread of the old core at the hero's next walk. Answers go to KompItems.log. Orders:
//   attach 1|0 · bit 1|0 (may the game run the script) · repair 1|0 (6616AF5) · things <n> <form> · records <n> <form> · dump
#define WIN32_LEAN_AND_MEAN
#define NOMINMAX
#include <windows.h>
#include <algorithm>
#include <atomic>
#include <cstdint>
#include <cstdio>
#include <cstring>
#include <iterator>
#include <memory>
#include <string>
#include <vector>

#define NAME "KompItems"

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

struct Node { void* data; Node* next; };
struct Form { void** table; Byte kind; Byte pad[3]; U flags; U id; };
struct Item { Node* lists; std::int32_t count; std::int32_t unused; Form* object; };
struct Bag { Node* items; void* owner; };
struct Value { U id; U pad; double value; Byte isShort; };
struct Fields { void* script; void* unused[2]; Node* values; void* more; };
static_assert(offsetof(Form, id) == 0x10 && offsetof(Item, object) == 0x10 && offsetof(Fields, values) == 0x18);
constexpr Byte weapon = 0x21, armour = 0x14;
constexpr U scriptId = 0x91b4d;               // variables 3 and 4
constexpr U levelField = 3, qualityField = 4;

Byte* game{};
template <class F> F at(U rva) { return reinterpret_cast<F>(game + rva); }
void* scriptOf(void* list) { return at<void* (*)(void*)>(0x6618210)(list); }
Fields* fieldsOf(void* list) { return at<Fields* (*)(void*)>(0x6618230)(list); }
void setScript(void* list, void* script) { at<void (*)(void*, void*)>(0x6621ce0)(list, script); }
void setFields(void* list, void* fields) { at<void (*)(void*, void*)>(0x6621d40)(list, fields); }
Fields* blank(void* script) { return at<Fields* (*)(void*)>(0x662eb70)(script); }
Byte* hero() { return *at<Byte**>(0x941f708); }
Bag* bagOf(Byte* person) { return at<Bag* (*)(void*)>(0x6617250)(person + 0x88); }

HANDLE logFile{};
double ticks{};
double now() { LARGE_INTEGER t{}; QueryPerformanceCounter(&t); return static_cast<double>(t.QuadPart) / ticks; }  // microseconds
template <class... T> void line(const char* format, T... values) {
    if (!logFile) return;
    SYSTEMTIME t{};
    GetLocalTime(&t);
    char text[512];
    int size = snprintf(text, sizeof text, "%02d:%02d:%02d.%03d ", t.wHour, t.wMinute, t.wSecond, t.wMilliseconds);
    size += snprintf(text + size, sizeof text - size, format, values...);
    size = std::min<int>(size, sizeof text - 2);
    text[size++] = '\n';
    DWORD done{};
    WriteFile(logFile, text, static_cast<DWORD>(size), &done, nullptr);
}

struct Entry { Entry* next; U id; Form* form; };
template <class F> void forms(F visit) {
    const auto table = game + 0x8fab540;
    const auto size = *reinterpret_cast<U*>(table + 8);
    const auto heads = *reinterpret_cast<Entry***>(table + 0x10);
    for (U i = 0; i < size; ++i) for (auto e = heads[i]; e; e = e->next) if (e->form) visit(e->form);
}
Form* formOf(U id) { return at<Form* (*)(U)>(0x66114b0)(id); }
// The script part of a record: WEAP +A8, ARMO +60, the pointer 8 behind it. Read from the tables of both classes.
void** scriptPlace(Form* form) { return reinterpret_cast<void**>(reinterpret_cast<Byte*>(form) + (form->kind == weapon ? 0xb0 : 0x68)); }

double valueOf(const Fields* fields, U id) {
    for (auto n = fields ? fields->values : nullptr; n; n = n->next)
        if (const auto v = static_cast<Value*>(n->data); v && v->id == id) return v->value;
    return -1;
}
void setValue(Fields* fields, U id, double value) {
    for (auto n = fields ? fields->values : nullptr; n; n = n->next)
        if (const auto v = static_cast<Value*>(n->data); v && v->id == id) v->value = value;
}
U born{};
void give(void* list, void* script) {
    if (!list || !script || scriptOf(list)) return;
    setScript(list, script);
    const auto fields = blank(script);
    ++born;
    setValue(fields, levelField, born);
    setValue(fields, qualityField, 1 + born % 11);
    setFields(list, fields);
}

// Stands in for 6634C80 at 67DDA01: a rolled row on its way to its holder.
void birth(Bag* bag, Form* form, void* list, int count) {
    if (form && (form->kind == weapon || form->kind == armour) && *scriptPlace(form) == formOf(scriptId)) {
        give(list, *scriptPlace(form));
        line("born %u form %08X count %d", born, form->id, count);
    }
    at<void (*)(Bag*, Form*, void*, int)>(0x6634c80)(bag, form, list, count);
}

// Stands in for 662EB70 at 6616AF5: a part of a pile gets fields. The game makes them blank, the repair copies the values.
bool repair{};
Fields* copied(void* script, void* sourceList) {
    const auto made = blank(script);
    const auto from = fieldsOf(sourceList);
    const auto level = valueOf(from, levelField);
    if (repair) for (auto n = from ? from->values : nullptr; n; n = n->next)
        if (const auto v = static_cast<Value*>(n->data)) setValue(made, v->id, v->value);
    line("part of a pile: level %.0f becomes %.0f, repair %d", level, valueOf(made, levelField), repair);
    return made;
}

void addToHero(Form* form, void* list) {
    const auto person = hero();
    (*reinterpret_cast<void (***)(void*, void*, void*, int)>(person))[0x228 / 8](person, form, list, 1);
}
void things(int count, Form* form) {
    const auto script = *scriptPlace(form);
    const double start = now();
    for (int i = 0; i < count; ++i) {
        const auto list = at<void* (*)(std::size_t)>(0x4702cb0)(0x20);
        at<void* (*)(void*)>(0x6614fc0)(list);
        give(list, script);
        addToHero(form, list);
    }
    line("things %d of %08X in %.1f ms", count, form->id, (now() - start) / 1000);
}
void records(int count, Form* form) {
    double longest = 0;
    const double start = now();
    for (int i = 0; i < count; ++i) {
        const double one = now();
        const auto made = at<Form* (*)(int)>(0x66270e0)(form->kind);
        (*reinterpret_cast<void (***)(void*, void*)>(made))[0x168 / 8](made, form);
        const auto bytes = reinterpret_cast<Byte*>(made);
        *reinterpret_cast<U*>(bytes + (form->kind == weapon ? 0xe0 : 0x98)) += static_cast<U>(i + 1);  // the price tells them apart
        at<void (*)(void*, void*)>(0x66f96d0)(bytes + (form->kind == weapon ? 0xc0 : 0x78), form);
        at<void (*)(void*, void*)>(0x6622dd0)(*at<void**>(0x9480018), made);
        at<void (*)(void*, void*)>(0x6703220)(*at<void**>(0x9482e80), made);
        longest = std::max(longest, now() - one);
        if ((i + 1) % 1000 == 0) line("records %d, the last %.0f us, the longest %.0f us", i + 1, now() - one, longest);
    }
    line("records %d of %08X in %.1f ms", count, form->id, (now() - start) / 1000);
}
void dump() {
    const auto bag = bagOf(hero());
    int rows = 0, all = 0, own = 0;
    double sum = 0;
    for (auto n = bag ? bag->items : nullptr; n; n = n->next) {
        const auto item = static_cast<Item*>(n->data);
        if (!item || !item->object) continue;
        ++rows;
        for (auto l = item->lists; l && l->data; l = l->next) {
            ++all;
            const auto fields = fieldsOf(l->data);
            const double level = valueOf(fields, levelField);
            if (level < 0) continue;
            sum += level * 16 + valueOf(fields, qualityField);
            if (++own <= 12) line("  %08X level %.0f quality %.0f", item->object->id, level, valueOf(fields, qualityField));
        }
    }
    line("bag: %d rows, %d lists, %d with fields, sum %.0f", rows, all, own, sum);
}
void attach(bool on) {
    void* script = formOf(scriptId);
    int count = 0;
    forms([&](Form* form) {
        if (form->kind != weapon && form->kind != armour) return;
        auto& place = *scriptPlace(form);
        if (on && !place) { place = script; ++count; }
        else if (!on && place == script) { place = nullptr; ++count; }
    });
    line("attach %d: %d kinds, script %p", on, count, script);
}

std::atomic<std::string*> orders{};
void obey(const std::string& text) {
    for (std::size_t from = 0; from < text.size();) {
        const auto end = std::min(text.find('\n', from), text.size());
        char what[32]{};
        int n = 0;
        U id = 0;
        const int got = sscanf_s(text.substr(from, end - from).c_str(), "%31s %d %x", what, static_cast<unsigned>(sizeof what), &n, &id);
        from = end + 1;
        if (got < 1) continue;
        const std::string order = what;
        const auto form = id ? formOf(id) : nullptr;
        const bool gear = form && (form->kind == weapon || form->kind == armour);
        if (order == "attach") attach(n != 0);
        else if (order == "repair") { repair = n != 0; line("repair %d", repair); }
        else if (order == "bit") {
            if (const auto script = formOf(scriptId)) { script->flags = n ? script->flags | 8 : script->flags & ~8u; line("bit %d", n); }
        }
        else if (order == "things" && gear) things(n, form);
        else if (order == "records" && gear) records(n, form);
        else if (order == "dump") dump();
        else line("order not known: %s %d %08X", what, n, id);
    }
}

// Every walk over the scripts of a bag. One line a second: the walks of the hero, of all, the longest, the longest gap between two of his.
struct { double second, mine, all, longest, last, gap; int walks, others; } sum{};
bool walk(Bag* bag, void* owner) {
    const bool his = owner == hero();
    if (his) if (const std::unique_ptr<std::string> text{orders.exchange(nullptr)}) obey(*text);
    const double start = now();
    const bool answer = at<bool (*)(Bag*, void*)>(0x6647f90)(bag, owner);
    const double end = now(), took = end - start;
    sum.all += took;
    if (his) {
        ++sum.walks;
        sum.mine += took;
        sum.longest = std::max(sum.longest, took);
        if (sum.last > 0) sum.gap = std::max(sum.gap, end - sum.last);
        sum.last = end;
    } else ++sum.others;
    if (end - sum.second > 1e6) {
        if (sum.walks) line("walk: his %d, mean %.1f us, longest %.1f us, others %d, all %.0f us a frame, longest gap %.1f ms",
            sum.walks, sum.mine / sum.walks, sum.longest, sum.others, sum.all / sum.walks, sum.gap / 1000);
        const double last = sum.last;
        sum = {};
        sum.second = end;
        sum.last = last;
    }
    return answer;
}

struct Call { U place, before; void* after; bool withList; };
const Call calls[]{
    {0x657928e, 0x6647f90, reinterpret_cast<void*>(&walk), false}, {0x6589cf9, 0x6647f90, reinterpret_cast<void*>(&walk), false},
    {0x6627092, 0x6647f90, reinterpret_cast<void*>(&walk), false}, {0x662d719, 0x6647f90, reinterpret_cast<void*>(&walk), false},
    {0x67dda01, 0x6634c80, reinterpret_cast<void*>(&birth), false},
    {0x6616af5, 0x662eb70, reinterpret_cast<void*>(&copied), true},  // the list that is copied stands in rbp there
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
    constexpr std::size_t slot = 32;
    Byte* board = nullptr;
    for (std::size_t step = 1; step < 4096 && !board; ++step)
        board = static_cast<Byte*>(VirtualAlloc(image + ((size + 0xffff) & ~std::size_t{0xffff}) + step * 0x10000, 4096,
                                                MEM_RESERVE | MEM_COMMIT, PAGE_READWRITE));
    if (!board) return 1;
    game = image;
    for (std::size_t i = 0; i < std::size(calls); ++i) {
        auto code = board + i * slot;
        if (calls[i].withList) { const Byte move[]{0x48, 0x89, 0xea}; std::memcpy(code, move, sizeof move); code += sizeof move; }  // mov rdx, rbp
        const Byte jump[6]{0xff, 0x25};
        std::memcpy(code, jump, sizeof jump);
        std::memcpy(code + sizeof jump, &calls[i].after, sizeof(void*));
    }
    DWORD ignored{};
    if (!VirtualProtect(board, 4096, PAGE_EXECUTE_READ, &ignored)) return 2;
    for (std::size_t i = 0; i < std::size(calls); ++i) {
        const auto distance = static_cast<std::int32_t>(board + i * slot - (image + calls[i].place + 5));
        if (!put(image + calls[i].place + 1, &distance, sizeof distance)) return 3;
    }
    return 0;
}

std::wstring beside(const wchar_t* ending) {
    HMODULE self{};
    wchar_t path[1024]{};
    GetModuleHandleExW(GET_MODULE_HANDLE_EX_FLAG_FROM_ADDRESS | GET_MODULE_HANDLE_EX_FLAG_UNCHANGED_REFCOUNT, reinterpret_cast<const wchar_t*>(&beside), &self);
    const auto size = GetModuleFileNameW(self, path, static_cast<DWORD>(std::size(path)));
    return std::wstring(path, size > 3 ? size - 3 : 0) + ending;
}
DWORD WINAPI listen(void*) {
    const auto path = beside(L"cmd");
    FILETIME seen{};
    for (;; Sleep(250)) {
        const auto file = CreateFileW(path.c_str(), GENERIC_READ, FILE_SHARE_READ, nullptr, OPEN_EXISTING, 0, nullptr);
        if (file == INVALID_HANDLE_VALUE) continue;
        FILETIME written{};
        GetFileTime(file, nullptr, nullptr, &written);
        if (CompareFileTime(&written, &seen)) {
            seen = written;
            char text[4096];
            DWORD size{};
            if (ReadFile(file, text, sizeof text, &size, nullptr) && size) delete orders.exchange(new std::string(text, size));
        }
        CloseHandle(file);
    }
}
}

#ifdef KOMP_FIXTURE
extern "C" __declspec(dllexport) U testInstall(Byte* image, std::size_t size) { return install(image, size); }
#endif
extern "C" __declspec(dllexport) const VersionData OBSEPlugin_Version{1, 1, NAME, "Krinik", 2, 0, {retail, obse022}, 0, 0, 0, {}};
extern "C" __declspec(dllexport) bool OBSEPlugin_Load(const Runtime* runtime) {
    if (!runtime || runtime->isEditor || (runtime->game != retail && runtime->game != obse022)) return false;
    const auto image = reinterpret_cast<Byte*>(GetModuleHandleW(nullptr));
    const auto nt = reinterpret_cast<const IMAGE_NT_HEADERS64*>(image + reinterpret_cast<const IMAGE_DOS_HEADER*>(image)->e_lfanew);
    if (nt->FileHeader.TimeDateStamp != 0xf19077a4 || nt->OptionalHeader.SizeOfImage != 0x9e1e000) return false;
    LARGE_INTEGER second{};
    QueryPerformanceFrequency(&second);
    ticks = static_cast<double>(second.QuadPart) / 1e6;
    const auto file = CreateFileW(beside(L"log").c_str(), GENERIC_WRITE, FILE_SHARE_READ, nullptr, CREATE_ALWAYS, FILE_ATTRIBUTE_NORMAL, nullptr);
    if (file != INVALID_HANDLE_VALUE) logFile = file;
    const U failed = install(image, nt->OptionalHeader.SizeOfImage);
    line(failed ? NAME " off, unknown code at exe+%X" : NAME " on", failed);
    if (!failed) if (const auto thread = CreateThread(nullptr, 0, listen, nullptr, 0, nullptr)) CloseHandle(thread);
    return !failed;
}
