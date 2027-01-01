-- arg save or load: the quick save or the quick load of the player. Control is back after about 6 s. [NOT-TESTED] as one file, its two halves ran in d35rupace57a.
local pc = controller()
if arg == "save" then pc:QuickSaveInput_Pressed() pc:QuickSaveInput_Released()
elseif arg == "load" then pc:QuickLoadInput_Pressed() pc:QuickLoadInput_Released()
else return "save or load" end
return "asked to " .. arg
