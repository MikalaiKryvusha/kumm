"""Response-driven screen methods for an operator's existing guarded Camera."""

from collections import Counter
import math
from pathlib import Path
import re
import time
import uuid


_TARGET = Path(__file__).with_name("target_state.lua").read_text(encoding="utf-8")

# Kept separate from the passive target probe. One selector permits one delegate only.
_QUEST = r"""
local ticket, mode, expected = arg:match("^(%x+) (%a+) ?(.*)$")
assert(ticket and #ticket == 32 and (mode == "read" or mode == "continue" or mode == "verify"), "selector")
local function reply(...)
    return "quest\t" .. ticket .. "\t" .. table.concat({...}, "\t") .. "\tend"
end
local function addr(o)
    assert(valid(o), "invalid object")
    local n = o:GetAddress()
    assert(math.type(n) == "integer" and n > 0, "invalid address")
    return tostring(n)
end
local function hex(s)
    return (s:gsub(".", function(c) return ("%02x"):format(c:byte()) end))
end
local function path(o)
    return assert(o:GetFullName():match("^%S+ (.+)$"))
end
local widget = StaticFindObject("/Script/UMG.Widget")
local user = StaticFindObject("/Script/UMG.UserWidget")
local function shown(o)
    return valid(o) and displayed(o, widget, user) and o:GetRenderOpacity() > 0
end
local pc = controller()
local hero = pc:K2_GetPawn()
local layout = pc.MyHUD:GetPrimaryGameLayout()
if not shown(layout) or hero:IsDead() or hero.ActorValuesPairingComponent.ObjectRefComponent.FormIDInstance ~= 20 then
    return reply("changed", "player")
end
local binding = table.concat({addr(pc), addr(hero), addr(hero:GetWorld()), addr(layout)}, ",")
local popup
for _, w in ipairs(FindAllOf("WBP_ModernMenu_QuestAdded_C") or {}) do
    if valid(w) and w:IsVisible() then
        if not shown(w) then return reply("changed", "unmounted popup") end
        if popup then return reply("ambiguous", "multiple popups") end
        popup = w
    end
end
local wrapper
for _, key in ipairs({"MenuStack","GameMenuStack","ModalStack","FadeWidgetStack","LoadingScreenStack"}) do
    local active = layout[key]:GetActiveWidget()
    if valid(active) then
        if wrapper or not active:GetFullName():match("^WBP_ModernMenu_QuestSkillPopup_C ") then
            return reply("ambiguous", "another menu")
        end
        wrapper = active
    end
end
if not popup then
    local hud = layout.GameStack:GetActiveWidget()
    local clock = FindFirstOf("VFreezeInMenuSubsystem")
    if wrapper or clock:IsFreezing() or not shown(hud)
        or not hud:GetFullName():match("^WBP_ModernHud_PrimaryLayout_C ") then
        return reply("changed", "HUD not restored")
    end
    return reply("absent", binding)
end
local button = popup.qadd_button_quit
if not shown(button) or not button:GetIsEnabled() or not popup:GetIsEnabled() then
    return reply("changed", "button unavailable")
end
local root, quit, owner = path(popup), path(button), path(layout)
if root:sub(1, #owner+1) ~= owner.."." or
    not root:match("%.WBP_ModernMenu_QuestSkillPopup_C_%d+%.WidgetTree_%d+%.WBP_ModernMenu_QuestAdded_C_%d+$")
    or (wrapper and root:sub(1, #path(wrapper)+1) ~= path(wrapper)..".")
    or quit:sub(1, #root) ~= root or not quit:sub(#root+1):match("^%.WidgetTree_%d+%.qadd_button_quit$") then
    return reply("changed", "wrong owner")
end
local rows = {}
for _, class in ipairs({"TextBlock", "RichTextBlock"}) do
    for _, w in ipairs(FindAllOf(class) or {}) do
        if valid(w) then
            local full = path(w)
            if full:sub(1, #root+1) == root.."." and shown(w) then
                local text = w:GetText():ToString()
                if text ~= "" then
                    local kind = full:sub(1, #quit+1) == quit.."." and "quit" or "text"
                    rows[#rows+1] = kind..":"..hex(full:sub(#root+1))..":"..hex(text)
                end
            end
        end
    end
end
table.sort(rows)
local signature = table.concat({binding, addr(popup), addr(button), wrapper and addr(wrapper) or "0",
    hex(root), hex(quit), #rows, table.concat(rows, "|")}, ";")
if mode ~= "continue" then return reply("visible", signature) end
if signature ~= expected or not shown(popup) or not shown(button)
    or addr(popup.qadd_button_quit) ~= addr(button) or not button:GetIsEnabled() then
    return reply("changed", "stale popup")
end
local event = "BndEvt__WBP_ModernMenu_QuestAdded_qadd_button_quit_K2Node_ComponentBoundEvent_2_CommonButtonBaseClicked__DelegateSignature"
popup[event](popup, button)
return reply("submitted", binding)
"""

def _over_container(body):
    """The same popup above an open loot list. The list, not the HUD, has to come back.

    Seen in Full RU d20ru60a op018: GameMenuStack holds the Container, ModalStack the QuestSkillPopup.
    _QUEST itself stays byte for byte, the archive readers compare it with recorded requests.
    """
    head, hud, tail = body.partition("if not popup then\n")
    _, close, tail = tail.partition('    return reply("absent", binding)\nend\n')
    head, stacks, layers = head.partition("local wrapper\n")
    active = "    if valid(active) then\n"
    if not (hud and close and stacks) or layers.count(active) != 1:
        raise ValueError("review changed popup reader")
    return head + "local wrapper, below\n" + layers.replace(active, """\
    if key == "GameMenuStack" and valid(active)
        and active:GetFullName():match("^WBP_ModernMenu_Container_C ") then
        below = active
    elseif valid(active) then
""") + """\
if not below then return reply("changed", "list not open") end
binding = binding .. "," .. addr(below)
if not popup then
    if wrapper or not shown(below) or not below:IsActivated() then
        return reply("changed", "list not restored")
    end
    return reply("absent", binding)
end
""" + tail


_QUEST_OVER_LIST = _over_container(_QUEST)

_LOCKS = frozenset(("Очень легкий", "Очень лёгкий", "Легкий", "Лёгкий", "Средний",
                    "Тяжелый", "Тяжёлый", "Сложный", "Очень тяжелый", "Очень тяжёлый",
                    "Очень сложный", "Нужен ключ", "Very Easy", "Easy", "Average", "Hard",
                    "Very Hard", "Needs a Key", "Requires a Key"))


def _check(condition, reason):
    if not condition:
        raise ValueError(reason)


def _numbers(field, count):
    values = tuple(map(float, field.split(",")))
    _check(len(values) == count and all(map(math.isfinite, values)), "invalid coordinates")
    return values


def _address(value):
    _check(re.fullmatch(r"[1-9][0-9]{0,18}", value), "invalid address")
    return int(value)


def _object(fields):
    ref, base, component, owner, name = fields
    if fields == ["-", "-", "0", "0", "-"]:
        return None
    _check(re.fullmatch("[0-9A-F]{16}", ref + base) and len(ref) == 8 and
           name.strip() and name != "-", "invalid object")
    return dict(ref=ref, mounted=base, component=_address(component), owner=_address(owner), name=name)


def _native(forms, ref, native, cell):
    """Steam 1.512.105.0. Interior containers only. Never dereference a substituted form."""
    player, room, target, base = (forms.form(n) for n in (0x14, cell, ref, native))
    if not target:
        return "absent", None
    pointers = (player, room, target, base)
    if (not all(pointers) or len(set(pointers)) != 4 or
            any(forms.u32(p + 16) != n for p, n in zip(pointers, (0x14, cell, ref, native))) or
            forms.kind(player) != 0x32 or forms.kind(target) != 0x31 or forms.kind(base) != 0x17 or
            forms.u64(forms.base + 0x941F708) != player or forms.u64(player + 0x80) != room or
            not forms.read(room + 0x79, 1)[0] & 1 or forms.u64(target + 0x80) != room or
            forms.u64(target + 0x50) != base or forms.u32(target + 12) & 0x820):
        return "changed", None
    return "bound", pointers


def _classify(data, ref, mounted, caption, key, action):
    target, focus, hit = data["target"], data["focus"], data["hit"]
    if not target:
        return "absent", "target"
    if (target["ref"], target["mounted"]) != (ref, mounted):
        return "changed", "mounted identity"
    if not focus:
        return "absent", "focus"
    if focus["ref"] != ref:
        return "blocked", "different focus"
    if target != focus:
        return "changed", "focus identity"
    if not hit:
        return "absent", "no blocking hit"
    if hit["owner"] != focus["owner"]:
        return "blocked", "first hit"
    if hit["name"] != focus["name"] or data["label"] != caption:
        return "changed", "actor or caption"
    hud = Counter(data["hud"])
    if not hud:
        return "absent", "HUD"
    if any(n != 1 for n in hud.values()):
        return "ambiguous", "duplicate HUD text"
    if not all(word in hud for word in (key, action, caption)):
        return "changed", "stale or incomplete HUD"
    extras = set(hud) - {key, action, caption}
    if not extras:
        return "ready", "matching prompt and hit"
    if len(extras) == 1 and extras <= _LOCKS:
        return "locked", "lock prompt"
    return "ambiguous", "unrecognized HUD"


def _sample(fields):
    identity, pose = fields[:2]
    handles = tuple(map(_address, identity.split(",")))
    _check(len(set(handles)) == len(handles) == 3, "invalid player")
    target, focus = _object(fields[2:7]), _object(fields[7:12])
    contact, actor, point, warning, label, count, *hud = fields[12:]
    _check(warning in ("true", "false", "unknown"), "invalid reticle response")
    _check(count == str(len(hud)) and all(hud), "incomplete HUD")
    hit = None
    if (contact, actor, point) != ("0", "-", "-"):
        hit = dict(owner=_address(contact), name=actor, point=_numbers(point, 3))
    locks = [word for word in hud if word in _LOCKS]
    return dict(player=handles, pose=_numbers(pose, 8), target=target, focus=focus,
                hit=hit, label=label, hud=hud, stealing=warning, lock=locks[0] if len(locks) == 1 else None)


def _quest_reply(fields, *, sending=False, binding=None, links=4):
    _check(len(fields) == 2, "invalid popup reply")
    state, value = fields
    if state in ("changed", "ambiguous"):
        return dict(state=state, reason=value)
    if sending:
        _check(state == "absent" or (state == "submitted" and value == binding), "uncertain Continue")
    else:
        _check(state != "submitted", "unexpected submission")
    if state == "visible":
        binding, popup, button, wrapper, root, quit, count, raw = value.split(";")
        _check(_address(popup) != _address(button), "aliased button")
        if wrapper != "0":
            _address(wrapper)
        path, button_path = (bytes.fromhex(v).decode() for v in (root, quit))
        _check(re.search(r"\.WBP_ModernMenu_QuestAdded_C_[0-9]+$", path) and
               re.fullmatch(re.escape(path) + r"\.WidgetTree_[0-9]+\.qadd_button_quit", button_path),
               "unbound button")
        rows = raw.split("|") if raw else []
        _check(str(len(rows)) == count, "partial popup")
        labels, buttons, paths = [], [], set()
        for row in rows:
            kind, name, text = row.split(":")
            full = path + bytes.fromhex(name).decode()
            label = bytes.fromhex(text).decode()
            is_quit = full.startswith(button_path + ".")
            _check(kind == ("quit" if is_quit else "text") and label and full not in paths,
                   "invalid popup text")
            paths.add(full)
            (buttons if is_quit else labels).append(label)
        result = dict(state=state, popup=path, text=labels, button=buttons, signature=value)
    else:
        _check(state in ("absent", "submitted"), "unexpected popup state")
        binding = value
        result = dict(state=state)
    ids = list(map(_address, binding.split(",")))
    _check(len(ids) == len(set(ids)) == links, "invalid layout")  # player, pawn, world, layout and the list below
    return dict(result, binding=binding)


class GameRoute:
    """One serialized operator route. A lost, late or malformed reply stops it permanently."""

    def __init__(self, cam, *, timeout=10.0):
        _check(math.isfinite(timeout) and timeout > 0, "positive timeout required")
        self.cam = cam
        self.timeout = timeout
        self.calls = []
        self._reply_at = None
        self._stopped = False
        self._submitted = set()

    def _exchange(self, event, body, selector, deadline, parse):
        if self._stopped:
            raise RuntimeError("unresolved operation, never resend")
        ticket = uuid.uuid4().hex
        start = time.monotonic()
        self._stopped = True
        if start >= deadline:
            raise TimeoutError("deadline before " + event)
        gap = None if self._reply_at is None else (start - self._reply_at) * 1000
        record = dict(event=event, ticket=ticket, gap_ms=gap, reply_ms=None, state="unconfirmed")
        self.calls.append(record)
        try:
            raw = self.cam.lua(body, ticket + " " + selector)
            self._reply_at = time.monotonic()
            record["reply_ms"] = (self._reply_at - start) * 1000
            if self._reply_at >= deadline:
                raise TimeoutError("late " + event)
            _check(isinstance(raw, str) and not any(c in raw for c in "\r\n\0"), "invalid reply")
            parts = raw.split("\t")
            _check(parts[:2] == [event, ticket] and parts[-1:] == ["end"], "unbound " + event)
            result = parse(parts[2:-1])
            if time.monotonic() >= deadline:
                raise TimeoutError("late validation of " + event)
            record["state"] = result["state"]
            self._stopped = False
            return result
        finally:
            record["elapsed_ms"] = (time.monotonic() - start) * 1000

    def target(self, forms, *, ref, native, mounted, cell, caption, key="E", action="Открыть"):
        """Inspect the current aim once. No state authorizes an activation."""
        start = time.monotonic()
        _check(all(type(n) is int and 0 < n <= 0xFFFFFFFF for n in (ref, native, mounted, cell)),
               "positive uint32 FormIDs required")
        words = (key, action, caption)
        _check(all(isinstance(w, str) and w and w == w.strip() and w.isprintable() for w in words)
               and len(set(words)) == 3, "exact distinct HUD words required")
        expected = f"{ref:08X}"
        before, pointers = _native(forms, ref, native, cell)
        result = dict(state=before, reason="native identity", ref=expected, native=f"{native:08X}",
                      cell=f"{cell:08X}", target=None, focus=None, pose=None, hit=None,
                      label=None, hud=[], lock=None, stealing="unknown", activation_allowed=False)

        def parse(fields):
            _check(fields, "empty target response")
            if fields[0] == "sample":
                result.update(_sample(fields[1:]))
                result["state"], result["reason"] = _classify(
                    result, expected, f"{mounted:08X}", caption, key, action)
            else:
                _check(len(fields) == 2 and fields[0] in ("changed", "ambiguous", "absent"),
                       "invalid target response")
                result["state"], result["reason"] = fields
            if _native(forms, ref, native, cell) != (before, pointers):
                result.update(state="changed", reason="native drift")
            return result

        if before == "bound":
            self._exchange("target", _TARGET, expected, start + self.timeout, parse)
        result["elapsed_ms"] = (time.monotonic() - start) * 1000
        return result

    def quest_added(self):
        """Read only. Include the displayed labels and the Continue button separately."""
        return self._exchange("quest", _QUEST, "read", time.monotonic() + self.timeout, _quest_reply)

    def continue_quest(self, *, title, body, language="ru", allow_update=False, over_list=False):
        """Read a fresh QuestAdded, submit at most once, then require a fresh HUD.

        With over_list the popup lies above an open loot list, and that same list has to come back.
        """
        heading, button = {"ru": ("Задание добавлено", "Продолжить"),
                           "en": ("Quest Added", "Continue")}[language]
        _check(all(isinstance(s, str) and s.strip() for s in (title, body)) and
               len({heading, title, body, button}) == 4, "distinct title and journal text required")
        deadline = time.monotonic() + self.timeout

        script, links = (_QUEST_OVER_LIST, 5) if over_list else (_QUEST, 4)

        def step(selector, **expect):
            return self._exchange("quest", script, selector, deadline,
                                  lambda fields: _quest_reply(fields, links=links, **expect))

        view = step("read")
        if view["state"] != "visible":
            return view
        text = Counter(view["text"])
        if len(view["button"]) > 1 or any(n > 1 for n in text.values()):
            return dict(view, state="ambiguous", reason="duplicate popup text")
        headings = [heading]
        if allow_update:
            headings.append({"ru": "Задание обновлено", "en": "Quest Updated"}[language])
        if (view["button"] != [button] or sum(text[s] for s in headings) != 1
                or not all(text[s] == 1 for s in (title, body))):
            return dict(view, state="changed", reason="unexpected popup text")
        signature = view["signature"]
        if signature in self._submitted:
            return dict(state="changed", reason="already submitted")
        self._submitted.add(signature)
        ack = step("continue " + signature, sending=True, binding=view["binding"])
        if ack["state"] in ("changed", "ambiguous", "absent"):
            return ack
        after = step("verify")
        if after == dict(state="absent", binding=view["binding"]):
            return dict(state="closed", popup=view["popup"], title=title)
        self._stopped = True
        return dict(state="unconfirmed", reason="HUD or disappearance unconfirmed", after=after)
