// Case 239. Passive bridge for one test save and the 24 points from case 236.
// Included inside observe.cpp's anonymous namespace. It never calls into TES.
namespace playback {
using namespace komp;
std::atomic<DWORD> thread{};
std::atomic<bool> failed{};
MsprSubscription* loads{};

void reject(U code){
    if(!failed.exchange(true))record(code,nullptr);
}

void onSave(P,const MsprEvent* event){
    auto info=static_cast<const MsprSaveEvent*>(event->data);
    if(!info || info->size<offsetof(MsprSaveEvent,phase)+sizeof(info->phase)){
        reject(93);
        return;
    }
    if(info->phase!=MSPR_SAVE_TES_LOADING)return;
    DWORD empty=0;
    if(!thread.compare_exchange_strong(empty,GetCurrentThreadId()))reject(93);
    record(46,nullptr);
}

bool selected(U point){
    if(point>=0x37f4a && point<=0x37f56)return true;
    switch(point){
    case 0x91e24: case 0x91e25: case 0x91e26: case 0x91e27: case 0x91e28:
    case 0x91e54: case 0x91e65: case 0x91e66: case 0x91f82: case 0x91f83: case 0x91fb4:
        return true;
    default:return false;
    }
}

// Only synchronous, already returned containers. No pointer crosses a call.
constexpr U maxMembers=64;
struct Rows { Row rows[maxMembers]; U count; };
bool snapshot(P container,Rows& out){
    __try {
        P node=static_cast<char*>(container)+0x10;
        U total=0;
        while(node){
            P row=get<P>(node,0);
            if(!row)return out.count==0 && !get<P>(node,8);
            const int n=get<int>(row,0);
            if(n<1 || static_cast<U>(n)>maxMembers-total)return false;
            P form=get<P>(row,8);
            if(!form || !id(form))return false;
            const auto kind=get<uint8_t>(form,8);
            if(kind!=0x23 && kind!=0x24)return false;
            total+=n;
            out.rows[out.count++]={id(form),static_cast<W>(n)};
            node=get<P>(node,8);
        }
        return true;
    } __except(diagnosticApi->faultHandled()) {
        return false;
    }
}

#ifdef KOMP_MOB_INPUT
struct Live final: Provider, birth::Choices {
    std::optional<birth::Population> manager;
    U picks{};
    std::optional<unsigned> pick(UID campaign,UID uid,std::size_t,unsigned bound) override {
        ++picks;
        if(campaign!=1 || !uid || !bound)return {};
        return 0;
    }
#else
struct Live final: Provider {
    EncounterManager manager{1,maxMembers};
#endif
    Ticket key{};
    U level{};
    uintptr_t component{};
    Rows roster{};
    U parentCalls{},selections{},recoveries{},rolls{};

    std::optional<unsigned> parent(Ticket t) override {
        ++parentCalls;
        return t==key ? std::optional<unsigned>(level) : std::nullopt;
    }
    std::optional<Roster> select(Ticket t,unsigned hero) override {
        ++selections;
        if(t!=key || hero!=level)reject(94);
        return std::nullopt; // The observer lets the engine make its ordinary call.
    }
    std::optional<Roster> recover(Ticket t) override {
        ++recoveries;
        if(t!=key)return std::nullopt;
        return Roster(roster.rows,roster.rows+roster.count);
    }
    std::optional<unsigned> face(UID,UID uid) override {
        ++rolls;
        return uid%2?80u:99u;
    }
    void run(U stage,Ticket t,komp::Event event){
#ifdef KOMP_MOB_INPUT
        const auto before=picks;
        const auto start=clockTicks();
        const auto reply=manager->prepare(t,event,*this,*this);
        const auto stop=clockTicks();
        timing(stage,start,stop,t.point,static_cast<U>(reply.status));
        if(stage==50){
            if(reply.status!=Status::reconcile || reply.value)reject(94);
        }else if(reply.status==Status::invalid && !reply.value){
            append(74,stage,t.point,0,0);
        }else if(reply.status==Status::ready && reply.value){
            const auto& group=*reply.value;
            append(53,stage,t.point,group.empty()?0:group.front().parent,static_cast<U>(group.size()));
            for(const auto& m:group){
                auto uid=m.life.uid;
                if(m.ticket!=t || m.maximum.health>UINT32_MAX || m.maximum.magicka>UINT32_MAX ||
                   m.maximum.fatigue>UINT32_MAX || m.equipment.size()>2)return reject(94);
                append(stage==51?54:55,uid,t.point,m.life.species,(m.life.face<<16)|m.life.level);
                append(65,uid,static_cast<U>(m.maximum.health),static_cast<U>(m.maximum.magicka),
                       static_cast<U>(m.maximum.fatigue));
                append(66,uid,m.combat,m.magic,m.stealth);
                append(67,uid,m.attack,m.traits.soul,m.traits.style);
                append(68,uid,m.frostResistance,m.magicResistance,m.fireWeakness);
                append(69,uid,static_cast<U>(m.inventory.size()),static_cast<U>(m.spells.size()),
                       static_cast<U>(m.equipment.size()));
                for(const auto& item:m.inventory)append(70,uid,item.id,item.count,item.script);
                for(const auto& spell:m.spells)append(71,uid,spell.id,spell.kind,spell.script);
                for(auto index:m.equipment)
                    append(72,uid,static_cast<U>(index),m.inventory.at(index).id,m.inventory.at(index).durability);
#ifdef KOMP_NUMERIC
                if(stage==51){
                    const auto begin=clockTicks();
                    const auto fields=birth::numericInput(m);
                    const auto end=clockTicks();
                    if(!fields || static_cast<U>(fields->level)!=m.life.level ||
                       fields->count>fields->differences.size())return reject(99);
                    timing(77,begin,end,t.point,fields->count);
                    append(75,uid,fields->resources[0],fields->resources[1],fields->resources[2]);
                    append(76,uid,fields->skills[0],fields->skills[1],fields->skills[2]);
                    for(unsigned j=0;j<fields->count;++j){
                        const auto& item=fields->differences[j];
                        append(78,uid,item.actorValue,static_cast<U>(item.amount),j);
                    }
                }
#endif
            }
        }else return reject(94);
        append(73,stage,t.point,before,picks);
#else
        auto start=clockTicks();
        auto reply=manager.resolve(t,event,*this);
        auto stop=clockTicks();
        timing(stage,start,stop,t.point,static_cast<U>(reply.status));
        if(stage==50){
            if(reply.status!=Status::reconcile || reply.value)reject(94);
        }else if(reply.status!=Status::ready || !reply.value){
            reject(94);
        }else{
            const auto& d=*reply.value;
            append(53,stage,t.point,d.parent,static_cast<U>(d.members.size()));
            for(const auto& a:d.members)
                append(stage==51?54:55,a.uid,t.point,a.species,(a.face<<16)|a.level);
        }
#endif
        append(56,parentCalls,selections,recoveries,rolls);
    }
};

// The manager and all its callbacks stay on the TES load thread. A broken
// observation is a rejected run, not a reason to interrupt a game operation.
Live live;
template<class F> void observe(F action) noexcept {
    if(failed.load())return;
    if(GetCurrentThreadId()!=thread.load()){
        reject(95);
        return;
    }
    try { action(); } catch(...) { reject(96); }
}

void begin(P point){
    if(!selected(id(point)))return;
    observe([&]{
        if(live.key.point)return reject(97);
        P base=get<P>(point,0x50);
        live.key={1,id(point),id(base),1,Origin::list,true};
        live.component=reinterpret_cast<uintptr_t>(base)+0x48;
        live.level=0;
    });
}
void parent(P actor,int16_t level){
    if(GetCurrentThreadId()!=thread.load() || !live.key.point)return;
    if(id(actor)!=0x14 || level<=0 || live.level)return reject(97);
    live.level=static_cast<U>(level);
}
bool claim(P component,W count){
    if(failed.load() || GetCurrentThreadId()!=thread.load() || !live.key.point)return false;
    if(live.component!=reinterpret_cast<uintptr_t>(component) || count!=1 || !live.level){
        reject(97);
        return false;
    }
    observe([&]{live.run(50,live.key,komp::Event::request);});
    return !failed.load();
}
void capture(P container,U point,U stage,Rows& rows){
    rows.count=0;
    if(!snapshot(container,rows)){
        reject(98);
        rows.count=0;
        return;
    }
    append(57,stage,point,rows.count,0);
    for(U i=0;i<rows.count;++i)
        append(stage,i,point,rows.rows[i].species,rows.rows[i].count);
}
void confirm(P container){
    observe([&]{
        capture(container,live.key.point,58,live.roster);
        if(failed.load())return;
        live.run(51,live.key,komp::Event::request);
        live.key={};
        live.component=0;
    });
}
void copied(P destination,P embedded,U stage){
    P point=static_cast<char*>(embedded)-0x110;
    if(!selected(id(point)))return;
    observe([&]{
        Rows copy{};
        capture(destination,id(point),stage,copy);
    });
}
void consume(P point,P list){
    if(!point || !selected(id(point)))return;
    observe([&]{
        if(!get<uint8_t>(point,0x130))return reject(97);
        live.run(52,{1,id(point),id(list),1,Origin::list,true},komp::Event::consume);
    });
}
}
