-- KUMM bug 199 probe 30: press «Назад» of the mod's «Облики» page through the footer event the mod hooks. Errors as text.
actions.kcsback = function()
    local ok, res = pcall(function()
        local ev = "BndEvt__WBP_Modern_CharacterCreation_PageFooter_FooterButton_K2Node_ComponentBoundEvent_3_CommonButtonBaseClicked__DelegateSignature"
        for _, f in ipairs(FindAllOf("WBP_Modern_CharacterCreation_PageFooter_C") or {}) do
            local p = f:IsValid() and f:GetParent()
            if p and p:IsValid() and p:GetFName():ToString() == "KCSContent" then
                local okb, btn = pcall(function() return f.FooterButton end)
                f[ev](f, okb and btn or f)
                return "back pressed"
            end
        end
        error("no «Облики» footer")
    end)
    return ok and res or ("PROBE ERROR " .. tostring(res))
end
