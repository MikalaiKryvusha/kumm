// Plan 147. Compile with the 0.4.0 fixture and actual launcher code. [TESTED: 2026-12-20 · testcases/reports/2026-12-20_komp110_notes.md]
using System;
using System.IO;
using System.Linq;
using System.Reflection;
using System.Windows.Forms;

static class NotesChecks
{
    const BindingFlags Hidden = BindingFlags.NonPublic | BindingFlags.Instance;
    static object Fixture(string method, params object[] args) =>
        typeof(LauncherChecks).GetMethod(method, BindingFlags.Static | BindingFlags.NonPublic).Invoke(null, args);
    static void Check(bool ok, string message) { if (!ok) throw new Exception(message); }

    [STAThread] public static void Main(string[] args)
    {
        if (!KrinikOblivionLauncher.Dry) throw new Exception("Dry run required");
        string root = (string)Fixture("Game", Path.Combine(args[0], "game"));
        string dir = Path.Combine(root, "Krinik_Stand");
        var pack = (KompPlanner)Fixture("Pack", dir, root, "0.4.0");
        Fixture("Install", pack, root);
        Games.Choose(root);
        Application.EnableVisualStyles();
        Ui.Init();
        var launcher = new Launcher();
        var form = launcher.Form;
        var plate = form.Controls.OfType<UpdatePlate>().Single();
        string fp = Games.Describe(root).Fingerprint;
        var feed = typeof(Launcher).GetField("feed", Hidden);
        var refresh = typeof(Launcher).GetMethod("Refresh", Hidden);
        string log = Path.Combine(Path.GetTempPath(), "KrinikOblivionLauncher.log");
        using (form)
        {
            // Visible to WinForms for PerformClick. No owner input, network feed or game process.
            form.ShowInTaskbar = false;
            form.Opacity = 0;
            form.Show();
            foreach (string state in new[] {"both", "launcher", "pack", "none", "both-rc"})
            {
                bool hasPack = state.Contains("both") || state == "pack";
                bool hasLauncher = state.Contains("both") || state == "launcher";
                string version = state == "both-rc" ? "v0.4.2-RC.1" : "v0.4.1";
                string other = new string('1', 64);
                Func<string,string,object> release = (tag, hash) => new {
                    tag_name=tag, html_url="https://invalid.example/wrong", body="krinik-game: 1.512.105.0 sha256:" + hash };
                var answer = Feed.Parse(KompJson.Write(new[] {
                    release("v8.0.0", other), release(hasPack ? version : "v0.4.0", fp),
                    release(hasLauncher ? "launcher-v1.1.1" : "launcher-v0.4.1", fp) }));
                feed.SetValue(launcher, answer);
                refresh.Invoke(launcher, null);
                foreach (var lang in new[] {Ui.Lang.Ru, Ui.Lang.En})
                {
                    Ui.Set(lang);
                    form.Relayout();
                    var links = plate.Controls.OfType<ReleaseNotesButton>().Where(n=>n.Visible).ToArray();
                    var tags = new[] {hasPack ? version : null, hasLauncher ? "launcher-v1.1.1" : null}.Where(x=>x!=null).ToArray();
                    Check(links.Length==tags.Length, state + " wrong link count " + links.Length + " kind " + Games.Describe(root).Kind);
                    foreach (var tag in tags)
                    {
                        var link = links.Single(n=>n.Release.Tag==tag);
                        var button = tag.StartsWith("launcher-") ? plate.LauncherButton : plate.BuildButton;
                        Check(button.Visible && link.Top>=button.Bottom && link.Bottom<=plate.Height, "position");
                        Check(link.Font.Size < button.Font.Size && link.Text==Ui.T("notes"), "label");
                        string heading = lang==Ui.Lang.Ru ? "русский:~:text=Русский" : "english:~:text=English";
                        int before = File.ReadAllLines(log).Length;
                        link.PerformClick();
                        var lines=File.ReadAllLines(log).Skip(before).ToArray();
                        var expected="https://github.com/" + BuildInfo.FeedRepo + "/releases/tag/" + tag + "#" + heading;
                        Check(lines.Length==1 && Uri.UnescapeDataString(lines[0]).EndsWith(expected), "wrong launch " + string.Join(" / ",lines));
                        Check(!form.Busy, "unexpected update");
                    }
                    if(state=="both" || state=="launcher" || state=="pack")
                        form.SaveSnapshot(Path.Combine(args[1],state+"-"+lang+"-"+args[2]+".png"));
                    Console.WriteLine(state+" "+lang+" "+string.Join(" ",tags));
                }
            }
        }
        Check(pack.Inspect(root).Status=="installed","changed installation");
    }
}
