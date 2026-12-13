local path=... or "../OblivionRemastered/github/mods/KrinikOblivionSmartSoulGems/"
local Ledger=assert(loadfile(path.."items.lua"))()
local M=assert(loadfile(path.."soul.lua"))()
local book=Ledger.new("test-world")
local function add(id,n)
    return book:add("player","Oblivion.esm:"..id,n or 1)
end
local stones=add("015B8E",5)
assert(#M.rows(book,"player")==1 and #M.rows(book,"player")[1].ids==5)
for _,id in ipairs(stones) do assert(book.items[id].id==id) end
local first,second=stones[1],stones[2]
book.items[first].charge=650
local plan=M.catch(book,"kill1",3,false)
assert(plan.remainder==0 and #plan.changes==2 and M.commit(book,plan))
assert(book.items[first].charge==800 and book.items[second].charge==90)
assert(not M.commit(book,plan) and not M.catch(book,"kill1",3,false))
local rows=M.rows(book,"player")
assert(#rows==3 and #rows[3].ids==3)
local save=book:encode()
book:move(second,"player","chest")
assert(book.items[second].charge==90 and #M.rows(book,"chest")==1)
assert(not pcall(Ledger.decode,save,"another"))
book=Ledger.decode(save,"test-world")
assert(book.items[second].owner=="player" and book.items[second].charge==90)
assert(not M.catch(book,"kill1",3,false))
local changed=M.catch(book,"kill2",5,false)
book:move(stones[3],"player","shop")
assert(not pcall(M.commit,book,changed) and book.items[second].charge==90)
book:move(stones[3],"shop","player")
assert(M.commit(book,changed))
assert(book.items[first].charge==800 and book.items[second].charge==800)
assert(#M.rows(book,"player")==4)
assert(M.use(book,first,150)==1077 and not book.items[first])
local star=add("000193")[1]
local quest=add("015208")[1]
local black=add("000192")[1]
book.items[black].charge=700
local p=M.catch(book,"black",5,true)
assert(M.commit(book,p) and p.remainder==700 and book.items[quest].charge==0 and book.items[star].charge==0)
book.items[star].charge=120
assert(M.use(book,star,100)==120 and book.items[star].charge==0)
book=Ledger.new("fresh")
local t={"023D67","023D69","015B8B","015B8C","015B8E"}
for i,maximum in ipairs({120,160,240,400,800}) do
    local id=add(t[i])[1]
    local _,limit=M.details(book,id,100)
    assert(limit==maximum)
    local _,low=M.details(book,id,50)
    local _,high=M.details(book,id,150)
    assert(low==({78,105,157,261,523})[i] and low+high==2*maximum)
    local prev=0
    for intelligence=0,300 do
        local _,amount=M.details(book,id,intelligence)
        assert(amount>=prev and amount>0 and book.items[id].charge==0)
        prev=amount
    end
    local _,below=M.details(book,id,99)
    local _,above=M.details(book,id,101)
    assert(below<limit and above>limit)

end
book=Ledger.new("spill")
local ids=add("023D67",6)
p=M.catch(book,"large",5,false)
assert(M.commit(book,p) and p.remainder==80 and #M.rows(book,"player")==6)
local none=M.catch(book,"none",1,false)
assert(none.remainder==120 and not M.commit(book,none))
local imported=book:add("player","Oblivion.esm:015B8E",1,650)[1]
assert(M.details(book,imported,100)==650 and not M.catch(book,"none",1,false))
local stale=M.catch(book,"next",1,false)
assert(not pcall(M.commit,Ledger.decode(book:encode(),"spill"),stale))
return "SmartSoulGems: limits, overflow, unique IDs, stacks, transfers, Star, black, quest, save isolation OK"
