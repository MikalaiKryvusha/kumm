-- Development stand only. Register in the OblvBench command module with the KOMP scene actions.
-- All reads are on demand. A command that changes a menu must be followed by a fresh read.
return function(V, actions)
    function V.komptext(selector)
        local text = {}
        for line in actions.widgets(selector or ""):gmatch("[^\n]+") do
            local label = line:match("\t(.+)")
            if label then text[#text+1] = label end
        end
        return table.concat(text, " | ")
    end

    function V.kompcontinue()
        local event = "BndEvt__WBP_ModernMenu_QuestAdded_qadd_button_quit_K2Node_ComponentBoundEvent_2_CommonButtonBaseClicked__DelegateSignature"
        for _,popup in ipairs(FindAllOf("WBP_ModernMenu_QuestAdded_C") or {}) do
            if popup:IsValid() and popup:IsVisible() and popup.qadd_button_quit:IsValid() then
                popup[event](popup, popup.qadd_button_quit)
                return "continue"
            end
        end
        return "no popup"
    end

    function V.kompdialogclose()
        local dialog = FindFirstOf("VDialogueMenuViewModel")
        if not (dialog and dialog:IsValid()) then return "no dialogue" end
        dialog:RegisterSendClickedCloseIcon()
        return dialog:GetFullName()
    end
end
