// Case 271. A creature is the parent of its items: level of the item =
// ceil(level of the creature * D100 / 80), at least 1, a throw for each slot.
// The oracle below walks the lists by itself and shares no code with the
// manager except the catalogue. Offline, no game.
#include "mob_init.hpp"
#include "catalogue.inc"
#include <iostream>
#include <map>
#include <set>
#include <string>

using namespace komp;
using namespace komp::birth;
namespace {
void require(bool ok,const std::string& what) {
    if (!ok) throw std::runtime_error(what);
}

// Records every question of the manager. The first question of a slot with a
// list is its throw, all other choices take a chosen edge.
struct Inputs final : Provider, Choices {
    unsigned hero{}, die{}, turn{};
    bool last{};                      // take the last entry instead of the first
    bool same{true};                  // one throw for all slots, or a different one each
    std::vector<unsigned> bounds;
    std::optional<unsigned> parent(Ticket) override { return hero; }
    std::optional<Roster> select(Ticket,unsigned) override { throw std::logic_error("list"); }
    std::optional<Roster> recover(Ticket) override { throw std::logic_error("recover"); }
    std::optional<unsigned> face(UID,UID) override { return 80u; } // the creature gets the level of the hero
    std::optional<unsigned> pick(UID,UID,std::size_t index,unsigned bound) override {
        require(index==bounds.size(),"replayed throw");
        bounds.push_back(bound);
        if (bound==100) return same ? die : (die+37*turn++)%100;
        return last ? bound-1 : 0;
    }
};

unsigned expectedLevel(unsigned parent,unsigned die) {
    // Rounded up with whole numbers, written differently from the manager.
    const unsigned product=parent*die;
    const unsigned level=product/80+(product%80 ? 1 : 0);
    return level<1 ? 1 : level;
}

unsigned lowest(const Table& list) {
    unsigned low=~0u;
    for (auto& row:list.choices) low=std::min(low,row.minimum);
    return list.choices.empty() ? 0 : low;
}
// Every leaf that a level may reach from a slot, by the rows of the lists. A
// list inside an open row is open at least on its lowest step.
void reach(const Catalogue& c,FormID id,unsigned level,std::set<FormID>& out,unsigned depth=0) {
    require(depth<16,"cycle");
    const auto it=c.lists.find(id);
    if (it==c.lists.end()) { out.insert(id); return; }
    if (depth) level=std::max(level,lowest(it->second));
    unsigned best=0;
    for (auto& row:it->second.choices) if (row.minimum<=level) best=std::max(best,row.minimum);
    for (auto& row:it->second.choices)
        if (row.minimum<=level && (it->second.allBelow || row.minimum==best))
            reach(c,row.value.id,level,out,depth+1);
}

// How many weapons the same answers have to give, replayed by the rule itself.
unsigned weapons(const Catalogue& c,FormID id,unsigned count,unsigned level,unsigned die,bool last,bool nested=false) {
    const auto it=c.lists.find(id);
    if (it==c.lists.end()) return c.items.at(id).type==0x50414557 ? 1 : 0;
    if (nested) level=std::max(level,lowest(it->second));
    unsigned best=0, total=0;
    for (auto& row:it->second.choices) if (row.minimum<=level) best=std::max(best,row.minimum);
    std::vector<const Choice*> open;
    for (auto& row:it->second.choices)
        if (row.minimum<=level && (it->second.allBelow || row.minimum==best)) open.push_back(&row);
    for (unsigned i=0;i<count;++i) {
        if (open.empty() || (it->second.none && die<it->second.none)) continue;
        const auto& row=last ? *open.back() : *open.front();
        // A choice among exactly 100 rows is answered with the throw, see pick.
        total+=weapons(c,row.value.id,row.value.count,level,die,last,true);
    }
    return total;
}

struct Tally { unsigned long long items{}, below{}, equal{}, above{}, checked{}; };

void one(const Catalogue& c,FormID species,unsigned hero,Inputs& in,Tally& tally,std::map<std::string,unsigned>& refused) {
    Population population(1,8);
    in.hero=hero;
    in.turn=0;
    in.bounds.clear();
    const auto result=population.prepare({1,species,species,1,Origin::direct,true},Event::request,in,in);
    unsigned armed=0;
    for (auto slot:c.profiles.at(species).items)
        armed+=weapons(c,slot.id,slot.count,c.lists.contains(slot.id) ? expectedLevel(hero,in.die) : hero,in.die,in.last);
    if (result.status!=Status::ready) {
        // Known limit of the former path: with two weapons it does not decide.
        // A weak item must never leave the creature without one.
        // The same answers with an item of the owner's own level: does the
        // table itself leave the creature unarmed?
        unsigned strong=0;
        for (auto slot:c.profiles.at(species).items) strong+=weapons(c,slot.id,slot.count,hero,in.die,in.last);
        ++refused[armed>1 ? "two weapons at once" : armed ? "REFUSED WITH ONE WEAPON" :
                  strong ? "DISARMED BY A WEAK ITEM" : "the table gives no weapon"];
        return;
    }
    require(armed==1 || !armed,"two weapons accepted");
    const auto& mob=result.value->front();
    require(mob.life.level==hero,"level of the creature");
    const auto& profile=c.profiles.at(species);
    // Allowed leaves by the levels the items claim, and each claim is a legal throw.
    for (auto* pair:{&profile.items,&profile.death}) {
        const auto& given=pair==&profile.items ? mob.inventory : mob.death;
        for (const auto& item:given) {
            ++tally.items;
            if (!item.level) {
                bool direct=false;
                for (auto slot:*pair) direct |= slot.id==item.id && !c.lists.contains(slot.id);
                require(direct,"item from a list without a level");
                continue;
            }
            bool legal=false, found=false;
            for (unsigned d=0;d<100;++d) legal |= expectedLevel(hero,d)==item.level;
            for (auto slot:*pair) {
                if (!c.lists.contains(slot.id)) continue;
                std::set<FormID> leaves;
                reach(c,slot.id,item.level,leaves);
                found |= leaves.contains(item.id);
            }
            require(legal,"impossible level of an item");
            require(found,"item above or beside its own level");
            if (in.same) require(item.level==expectedLevel(hero,in.die),"wrong throw");
            ++(item.level<hero ? tally.below : item.level==hero ? tally.equal : tally.above);
            ++tally.checked;
        }
    }
}
}

int main() try {
    const auto& c=compiledProfiles();
    require(childLevel(100,64)==80 && childLevel(100,80)==100 && childLevel(100,99)==124 &&
            childLevel(20,64)==16 && childLevel(300,0)==1 && childLevel(1,1)==1,"examples of the book");
    for (unsigned parent:{1u,7u,40u,100u,372u,32767u})
        for (unsigned d=0;d<100;++d) require(childLevel(parent,d)==expectedLevel(parent,d),"formula");

    std::map<std::string,unsigned> refused;
    Tally all;
    unsigned births=0;
    for (auto& [species,profile]:c.profiles)
        for (unsigned hero:{1u,5u,20u,40u,125u,372u})
            for (unsigned d=0;d<100;++d)
                for (bool last:{false,true}) {
                    Inputs in;
                    in.die=d; in.last=last;
                    one(c,species,hero,in,all,refused);
                    ++births;
                }
    std::cout<<births<<" births, "<<all.checked<<" items with a level of their own: below "<<all.below
             <<", equal "<<all.equal<<", above "<<all.above<<"\n";

    // Two slots with lists of one creature have to be able to differ.
    unsigned differing=0, several=0;
    for (auto& [species,profile]:c.profiles) {
        unsigned lists=0;
        for (auto slot:profile.items) lists+=c.lists.contains(slot.id);
        if (lists<2) continue;
        ++several;
        Population population(1,8);
        Inputs in;
        in.hero=100; in.die=20; in.same=false;
        const auto result=population.prepare({1,species,species,1,Origin::direct,true},Event::request,in,in);
        if (result.status!=Status::ready) continue;
        std::set<unsigned> levels;
        for (auto& item:result.value->front().inventory) if (item.level) levels.insert(item.level);
        differing+=levels.size()>1;
    }
    std::cout<<several<<" species with several lists, "<<differing<<" carry items of different levels\n";
    require(!several || differing,"one throw for the whole creature");
    for (auto& [name,count]:refused) std::cout<<"refused, "<<name<<": "<<count<<"\n";
    require(!refused.contains("DISARMED BY A WEAK ITEM"),"a weak item disarmed a creature");
    require(!refused.contains("REFUSED WITH ONE WEAPON"),"refused although the rule gives one weapon");
    require(!refused.contains("the table gives no weapon"),"an open row gave nothing");

    // Independent throws: four of five items weaker than their owner.
    struct Random final : Provider, Choices {
        unsigned long long state=20261223;
        unsigned next(unsigned bound) {
            state^=state<<13; state^=state>>7; state^=state<<17;
            return static_cast<unsigned>((state>>16)%bound);
        }
        std::optional<unsigned> parent(Ticket) override { return 1000u; }
        std::optional<Roster> select(Ticket,unsigned) override { throw std::logic_error("list"); }
        std::optional<Roster> recover(Ticket) override { throw std::logic_error("recover"); }
        std::optional<unsigned> face(UID,UID) override { return 80u; }
        std::optional<unsigned> pick(UID,UID,std::size_t,unsigned bound) override { return next(bound); }
    } random;
    Tally spread;
    unsigned strongest=0;
    for (unsigned round=0;round<600;++round)
        for (auto& [species,profile]:c.profiles) {
            Population population(1,8);
            const auto result=population.prepare({1,species,species,1,Origin::direct,true},Event::request,random,random);
            if (result.status!=Status::ready) continue;
            for (auto& item:result.value->front().inventory) {
                if (!item.level) continue;
                ++spread.checked;
                spread.below+=item.level<1000;
                strongest=std::max(strongest,item.level);
            }
        }
    const double share=100.0*static_cast<double>(spread.below)/static_cast<double>(spread.checked);
    std::cout<<spread.checked<<" independent items of creatures of level 1000: "<<share<<" % weaker, strongest "<<strongest<<"\n";
    require(share>79 && share<81 && strongest==1238,"distribution of the rule");
    std::cout<<"PASS items take their level from the creature\n";
    return 0;
} catch (const std::exception& error) {
    std::cout<<"FAIL "<<error.what()<<"\n";
    return 1;
}
