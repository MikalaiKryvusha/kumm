local file="D:/work/ai_sandbox/OblivionRemastered/github/mods/KrinikOblivionCharacterSaver/"
local created=assert(loadfile(file.."created.lua"))()
for i,pair in ipairs({"Янв Jan","Фев Feb","Мар Mar","Апр Apr","Май May","Июн Jun","Июл Jul","Авг Aug","Сен Sep","Окт Oct","Ноя Nov","Дек Dec"}) do
    local ru,en=pair:match("^(%S+) (%S+)$")
    local iso=("2026-%02d-07"):format(i)
    assert(created(iso,true)==ru.." 7, 2026" and created(iso,false)==en.." 7, 2026")
end
assert(created("2026-12-13",true)=="Дек 13, 2026")
assert(created("2026-12-13",false)=="Dec 13, 2026")
assert(created("2028-02-29",true)=="Фев 29, 2028")
for _,bad in ipairs({"","2026-02-29","1900-02-29","2026-00-25","2026-04-31","2026-08-00"}) do
    assert(created(bad,true)=="—")
end
assert(created(nil,false)=="—")
return "24 month labels, 2 reference dates, leap year and 7 missing or invalid dates OK"