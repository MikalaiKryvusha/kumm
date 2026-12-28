"""Exercise the stand's actual Python and Lua confirmation gates without a game.

python -B -X utf8 testcases/tools/test_komp_magic_delete.py [r24b output]
"""
import ast
from pathlib import Path
import subprocess
import sys
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import komp_magic_delete as test

REPLAY = None
NAME = "Звездный свет"
RU = f"Удалить заклинание «{NAME}»?"
EN = "Delete the spell “Star Light”?"
PATH = ("RichTextBlock /Game/Transient.Menu_23.WidgetTree_2147479022.WBP_MessageMenuSpecific_Default"
        ".WidgetTree_2147479021.message_text.WidgetTree_2147479017.rich_text_block\t")


class Remote:
    def __init__(self, reread, final, visible):
        self.reread, self.final = reread, final
        self.visible = visible
        self.clicks = 0

    def ask(self, body, arg=""):
        assert body in (test.ASKED, test.YES, test.CANCEL, test.LIGHT, test.READY, test.CHANGE, test.CHANGED)
        visible = PATH+self.reread if body == test.ASKED else self.visible
        # Use the same Lua byte comparison and actual input chunk as the running stand.
        lua = """
local count = 0
local text = "KrinikSpellPrompt1"
local arg = "%s"
local actions={widgets=function() return [=[%s]=] end}
local vm = {}
local w = {}
function w:GetFullName() return "WBP_ModernMenu_Message_C /Game/Transient.Menu_23" end
function w:IsVisible() return true end
function w:GetClass() return self end
function w:GetFName() return self end
function w:ToString() return "WBP_ModernMenu_Message_C" end
local player={IsActivated=function() return true end, GetViewModelRef=function(self) return self end,
              GetCurrentPage=function() return 2 end}
local layout={ModalStack={DisplayedWidget=w},GameMenuStack={DisplayedWidget=player}}
local function controller() return {MyHUD={GetPrimaryGameLayout=function() return layout end}} end
function vm:GetFullName() return "WBP_ModernMenu_Message_C /Game/Transient.Menu_23" end
function vm:IsVisible() return true end
function vm:GetMessage() return self end
function vm:ToString() return text end
function vm:RegisterSendClickedButton(i) assert(i==%d) count=count+1 end
local function FindFirstOf() return vm end
local selected={GetInventoryIndex=function() return 7 end,GetAddress=function() return %d end}
local row={GetAddress=function() return 101 end,GetInventoryIndex=function() return 7 end}
local view={BP_GetSelectedItem=function() return row end, GetAddress=function() return 88 end}
local list={ListView=view,GetListView=function() return view end,GetSize=function() return 2 end,
  GetCurrentElementIndex=function() return 1 end,GetItemAt=function(_,n) if n==1 then return row end end}
function list:NavigateToIndex(n) assert(n==1) end
local page={IsVisible=function() return true end,Magic_Spell_List=list,CurrentHoveredItem=selected,
            IsActivated=function() return true end,IsQuickWheelOpen=false}
local function FindAllOf(name) if name=="WBP_ModernMenu_MagicMenu_C" then return {page} end end
local function valid(x) return x~=nil end
%s
local function submit()
%s
end
local answer=submit()
print(answer)
print(count)
""" % (arg, visible, 0 if body == test.CANCEL else 1, getattr(self, "selection", 101),
       getattr(self, "change", ""), body)
        response = subprocess.run(["lua", "-"], input=lua.encode(), capture_output=True, check=True)
        answer, clicks = response.stdout.decode().splitlines()
        self.clicks += int(clicks)
        return answer


class Confirmation(unittest.TestCase):
    def test_cancel_before_cleanup(self):
        for way in ("No", "Escape", "leave"):
            for prompt in ("", RU, EN):
                if way == "No" and not prompt:
                    continue
                remote = Remote(RU, RU, PATH + RU)
                calls, checks = [], []
                def ask(body, arg=""):
                    if body == test.ASKED:
                        return "" if remote.clicks else prompt
                    calls.append(body)
                    return remote.ask(body, arg)
                stand = test.Magic.__new__(test.Magic)
                stand.g = SimpleNamespace(ask=ask, pid=1)
                stand.r = SimpleNamespace(language="ru", close=lambda: None,
                                          check=lambda case, ok, *facts: checks.append(ok))
                with patch.object(test.time, "sleep"), patch.object(test.k, "post_key"):
                    if prompt == EN:
                        with self.assertRaises(SystemExit):
                            stand.cancel(way, RU, NAME)
                    else:
                        stand.cancel(way, RU, NAME)
                self.assertEqual(checks, [] if way == "No" else [not prompt])
                self.assertEqual(calls, [test.CANCEL] if prompt == RU else [])
                self.assertEqual(remote.clicks, int(prompt == RU))

    def test_no_on_changed_prompt(self):
        remote = Remote(RU, EN, PATH + EN)
        self.assertEqual(remote.ask(test.CANCEL, RU.encode().hex()), "changed")
        self.assertEqual(remote.clicks, 0)

    def test_native_footer(self):
        setup = """
local title="Удалить"
local count=0
local function valid(w) return w~=nil end
local function widget(text)
 return {IsVisible=function() return true end, GetRenderOpacity=function() return 1 end,
    GetFName=function() return {ToString=function() return text end} end,
    GetText=function() return {ToString=function() return text end} end}
end
local m=widget("magic")
local item={GetAddress=function() return 7 end,GetInventoryIndex=function() return 7 end}
local view={BP_GetSelectedItem=function() return item end,GetAddress=function() return 88 end}
m.Magic_Spell_List={ListView=view,GetListView=function() return view end,
 GetCurrentElementIndex=function() return 0 end,GetSize=function() return 1 end,
 GetItemAt=function() return item end}
m.IsQuickWheelOpen=false
m.CurrentHoveredItem=item
function m:IsActivated() return true end
function m:GetViewModelRef() return self end
function m:GetCurrentPage() return 2 end
local layout={ModalStack={},GameMenuStack={DisplayedWidget=m}}
local function controller() return {MyHUD={GetPrimaryGameLayout=function() return layout end}} end
local w=widget("bound")
w.Text_ActionName=widget(title)
w.KeyboardOverlay=widget("overlay")
w.InputKey=widget("key")
w.InputKey.text_block=widget("Shift + ЛКМ")
w.InputActionWidget={EnhancedInputAction=widget("InputAction_1")}
function w:BP_OnClicked() count=count+1 end
local footer=widget("footer")
footer.BA_Box=widget("box")
footer.BA_Box.GetChildrenCount=function() return 1 end
footer.BA_Box.GetChildAt=function() return w end
local hidden=widget("hidden")
hidden.IsVisible=function() return false end
local empty=widget("empty")
local rows={hidden,empty,footer}
local function FindAllOf(name)
 if name=="WBP_ModernMenu_MagicMenu_C" then return {m} end
 if name=="WBP_ModernMenu_Message_C" then return {} end
 assert(name=="WBP_Modern_Menu_Player_Footer_C")
 return rows
end
"""
        for change, expected in [("", 1), ('title="Delete" w.Text_ActionName=widget(title) w.InputKey.text_block=widget("Shift + LMB")', 1),
                                 ('w.InputKey.text_block=widget("Del")', 0),
                                 ('w.InputKey.text_block=widget("Shift + LMB")', 0),
                                 ('layout.ModalStack.DisplayedWidget=m', 0),
                                 ('m.CurrentHoveredItem=view', 0),
                                 ('function view:BP_GetSelectedItem() return nil end', 0),
                                 ('function m.Magic_Spell_List:GetCurrentElementIndex() return 1 end', 0),
                                 ('w.Text_ActionName=widget("Del  Удалить")', 0),
                                 ('w.InputActionWidget.EnhancedInputAction=widget("IA_SaveLoad_Delete")', 0),
                                 ('w.KeyboardOverlay.IsVisible=function() return false end', 0),
                                 ('w.InputKey.text_block=widget("")', 0),
                                 ('rows={footer,footer}', 0)]:
            lua = setup+change+'\nlocal arg="0 7 "..title\nlocal function press()\n'+test.CHECKED_PRESS+"\nend\npress() print(count)"
            run = subprocess.run(["lua", "-"], input=lua.encode(), capture_output=True, check=True)
            self.assertEqual(int(run.stdout), expected, change)

    def verify(self, language, name, first, second, final, ok=False, visible=None):
        remote = Remote(second, final, PATH+final
                        if visible is None else visible)
        failures = []
        stand = test.Magic.__new__(test.Magic)
        stand.g = remote
        stand.target = (name, "1 7 ")
        stand.r = SimpleNamespace(language=language, check=lambda *args: failures.append(args))
        with patch.object(test.time, "sleep"), patch("builtins.print"):
            if ok:
                stand.confirm(first, name)
            else:
                with self.assertRaises(SystemExit):
                    stand.confirm(first, name)
        self.assertEqual(len(failures), int(not ok))
        self.assertEqual(remote.clicks, int(ok))

    def test_exact_display(self):
        for language, name, text in [("ru", NAME, RU), ("en", "Star Light", EN),
                                     ("en", "Огонь % 2", "Delete the spell “Огонь % 2”?")]:
            self.verify(language, name, text+" ", text, text+" ", True)

    def test_reject_at_each_read(self):
        damaged = "".join(chr(b if b < 128 else 0xff00+b) for b in RU.encode())
        for wrong in ("", "?", NAME, RU+"?", RU.replace(NAME, "Ясновидение"), damaged, EN, "KrinikSpellPrompt1"):
            for position in range(3):
                reads = [RU]*3
                reads[position] = wrong
                self.verify("ru", NAME, *reads)
        self.verify("xx", NAME, RU, RU, RU)

    def test_every_positive_caller(self):
        tree = ast.parse(Path(test.__file__).read_text("utf8"))
        calls = sorted((n.lineno, n.args[1].id) for n in ast.walk(tree)
                       if isinstance(n, ast.Call) and getattr(n.func, "attr", "") == "confirm")
        self.assertEqual([name for _, name in calls], ["water", "water", "water", "night"])
        self.assertEqual(Path(test.__file__).read_text("utf8").count("RegisterSendClickedButton(1)"), 1)

    def test_correct_model_but_damaged_screen(self):
        for visible in ("", "Text /Game/Transient.Menu_23.Title\t?", "Text /Game/Other.Title\t"+RU,
                        "Text /Game/Transient.Menu_230.Title\t"+RU,
                        "Text /Game/Transient.Menu_23.Title\t"+RU+" extra", PATH+"?", PATH+RU+" extra",
                        PATH.replace("Menu_23.", "Menu_230.")+RU, PATH+RU+"\n"+PATH+RU,
                        PATH.replace("message_text", "other_text")+RU, PATH+"KrinikSpellPrompt1"):
            self.verify("ru", NAME, RU, RU, RU, visible=visible)

    def test_d3_requires_proof_before_yes(self):
        for result, current, at_click, expected in (
                ("NOT LIT", "ready", 101, 0), ("no menu", "ready", 101, 0),
                ("requested", "unsettled", 101, 0), ("requested", "ready", 102, 0),
                ("lit by the event of the pointer", "ready", 101, 0),
                ("requested", "ready", 101, 1)):
            remote = Remote(RU, RU, PATH+RU)
            remote.selection = at_click
            submit = remote.ask
            remote.ask = lambda body, arg="": (result if body == test.CHANGE else current
                                               if body == test.CHANGED else submit(body, arg))
            stand = test.Magic.__new__(test.Magic)
            stand.g = remote
            stand.r = SimpleNamespace(language="ru", check=lambda *a: None)
            stand.fresh = lambda: None
            stand.new = lambda form: NAME if form == test.WATER else "Other"
            navigate = stand.light
            stand.light = lambda name, *args: navigate(name, *args) if args else None
            stand.names = lambda: [NAME, "Other"]
            stand.rows = lambda: [{"row": "0", "index": "3", "name": NAME},
                                  {"row": "1", "index": "7", "name": "Other"}]
            stand.ask = lambda how: RU
            stand.page = lambda: sys.exit("end of first D3 attempt")
            with patch.object(test.time, "sleep"), patch("builtins.print"), self.assertRaises(SystemExit):
                stand.d3()
            self.assertEqual(remote.clicks, expected, (result, current, at_click))

    def test_selection_before_and_during_consent(self):
        remote = Remote(RU, RU, PATH + RU)
        clear = "layout.ModalStack.DisplayedWidget=nil "
        target = "1 7 "
        reply = target + RU.encode().hex()
        for change in ("function list:GetCurrentElementIndex() return 0 end",
                       "function view:BP_GetSelectedItem() return nil end",
                       "function view:BP_GetSelectedItem() return view end",
                       "function list:GetListView() return row end",
                       "function list:GetSize() return 1 end",
                       "function row:GetInventoryIndex() return 8 end",
                       "page.IsQuickWheelOpen=true", "page.CurrentHoveredItem=view",
                       "function FindAllOf() return {page,page} end"):
            remote.change = clear + change
            self.assertNotEqual(remote.ask(test.READY, target+"-"), "ready", change)
            remote.change = change
            self.assertNotEqual(remote.ask(test.YES, reply), "answered 1", change)
        self.assertEqual(remote.clicks, 0)
        remote.change = clear
        self.assertEqual(remote.ask(test.LIGHT, target+"-"), "requested")
        self.assertEqual(remote.ask(test.READY, target+"-"), "ready")
        remote.change = ""
        self.assertEqual(remote.ask(test.READY, target+"-"), "unexpected modal")
        self.assertEqual(remote.ask(test.CHANGE, reply), "requested")
        self.assertEqual(remote.ask(test.CHANGED, reply), "ready")
        self.assertEqual(remote.ask(test.YES, reply), "answered 1")
        self.assertEqual(remote.clicks, 1)

    def test_navigation_settles_without_second_move(self):
        stand = test.Magic.__new__(test.Magic)
        calls = []
        replies = iter(["requested", "unsettled", "ready", "unexpected modal"])
        def ask(body, arg):
            calls.append(body)
            return next(replies)
        stand.g = SimpleNamespace(ask=ask, pid=1)
        rows = [{"row": "1", "index": "7", "name": NAME}]
        stand.rows = lambda: rows
        with patch.object(test.time, "sleep"), patch.object(test.k, "post_key") as key:
            stand.light(NAME)
            with self.assertRaises(SystemExit):
                stand.ask("key")
            key.assert_not_called()
            rows.append(dict(rows[0], row="0"))
            with self.assertRaises(SystemExit):
                stand.light(NAME)
            self.assertIsNone(stand.target)
        self.assertEqual(calls, [test.LIGHT, test.READY, test.READY, test.READY])

    def test_r24b(self):
        if REPLAY is None:
            self.skipTest("supply r24b output for the original two prompts")
        lines = REPLAY.read_text("utf8").splitlines()
        for line in (62, 88):
            seen = lines[line-1].split("seen: ")[1].split(" · wanted:")[0]
            self.assertIn("￐", seen)
            self.verify("ru", NAME, seen, RU, RU)
            self.verify("ru", NAME, RU, RU, seen)

    def test_d4_all_tab(self):
        for lang, (flare, heal) in test.PROTECTED.items():
            stand = test.Magic.__new__(test.Magic)
            stand.r = SimpleNamespace(language=lang)
            stand.g = SimpleNamespace(ask=lambda body: "all requested" if body == test.ALL_TAB else "no menu")
            correct = [{"name": flare}, {"name": heal}]
            values = iter([[{"name": heal}], correct])
            with patch.object(test.time, "sleep"):
                stand.rows = lambda: next(values)
                self.assertEqual(stand.all_rows(), correct)
                for bad in ([{"name": heal}], correct + [{"name": flare}]):
                    stand.rows = lambda: bad
                    with self.assertRaises(SystemExit):
                        stand.all_rows()

    def test_d4_stops_at_first_modal_without_answer(self):
        stand = test.Magic.__new__(test.Magic)
        seen = []
        def ask(body, arg):
            seen.append(body)
            return {test.CHECKED_PRESS: "pressed button", test.READY: "unexpected modal"}[body]
        stand.g = SimpleNamespace(ask=ask)
        stand.r = SimpleNamespace(language="en", until=lambda read, *_: read())
        stand.fresh = lambda *args: None
        stand.all_rows = lambda: [{"name": n} for n in test.PROTECTED["en"]]
        stand.light = lambda name: setattr(stand, "target", (name, "0 7 "))
        with patch("builtins.print"), self.assertRaisesRegex(SystemExit, "unexpected dialog"):
            stand.d4()
        self.assertEqual(seen, [test.CHECKED_PRESS, test.READY])


if __name__ == "__main__":
    if len(sys.argv) > 1:
        REPLAY = Path(sys.argv.pop(1))
    unittest.main()
