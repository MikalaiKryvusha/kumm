using System;
using System.IO;
using System.Linq;
using System.Reflection;
using System.Windows.Forms;

static class NotesChecks
{
    [System.Runtime.InteropServices.DllImport("user32.dll")]
    static extern bool GetUpdateRect(IntPtr window, IntPtr rect, bool erase);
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
            if (!Frames.On) form.Opacity = 0;
            form.Show();
            if(!MetalWindow.SnapshotMode){
                typeof(MetalWindow).GetField("dpi", Hidden).SetValue(form,int.Parse(args[2]));
                form.Relayout();
                var done=typeof(Launcher).GetField("feedDone",Hidden);
                for(int i=0;i<700 && (!(bool)done.GetValue(launcher) || (bool)typeof(Launcher).GetField("searching",Hidden).GetValue(launcher));i++){Application.DoEvents();System.Threading.Thread.Sleep(10);}
                Check((bool)done.GetValue(launcher),"initial feed timeout");
            }
            // A pack does not own the active launcher. Dry mode records attempted starts.
            var stray = Path.Combine(dir, "KrinikOblivionLauncher.exe");
            File.WriteAllText(stray, "inert");
            foreach (bool update in new[] {true, false})
            {
                var job = new BuildUpdate { GameDir=root, BundleDir=dir,
                    Release=new Feed.Release { Number=ReleaseNumber.Parse("0.4.0") } };
                typeof(Launcher).GetMethod("Finished", Hidden).Invoke(launcher,new object[]{job,update,null});
                Check(!form.IsDisposed && form.Visible && File.ReadAllText(stray)=="inert", "pack handed off to bundled launcher");
                Check(!File.ReadAllText(log).Contains(stray), "attempted bundled launcher start");
            }
            var broken = Feed.Parse(KompJson.Write(new object[] {
                new { tag_name="launcher-v1.1.1", assets=new object[0] },
                new { tag_name="v0.4.1", body="krinik-game: 1.512.105.0 sha256:" + fp,
                      assets=new[]{ new { name="manifest.json", size=100, digest="sha256:"+fp, browser_download_url="https://example.invalid/manifest.json" }} }
            }));
            feed.SetValue(launcher,broken);
            refresh.Invoke(launcher,null);
            Check(!plate.BuildButton.Visible && !plate.LauncherButton.Visible,"incomplete launcher offered");
            var main=(MetalButton)typeof(Launcher).GetField("main", Hidden).GetValue(launcher);
            Check(main.Enabled && main.Visible && main.Text==Ui.T("btn.play"),"Play blocked by incomplete launcher");
            typeof(Launcher).GetMethod("UpdateLauncher",Hidden).Invoke(launcher,null);
            Check(!form.Busy,"stale launcher click dispatched");
            foreach (string state in new[] {"both", "launcher", "pack", "none", "both-rc"})
            {
                bool hasPack = state.Contains("both") || state == "pack";
                bool hasLauncher = state.Contains("both") || state == "launcher";
                string version = state == "both-rc" ? "v0.4.2-RC.1" : "v0.4.1";
                string other = new string('1', 64);
                Func<string,string,object> release = (tag, hash) => new {
                    tag_name=tag, html_url="https://invalid.example/wrong", body="krinik-game: 1.512.105.0 sha256:" + hash,
                    assets=new[]{ new { name=tag.StartsWith("launcher-") ? "KrinikOblivionLauncher_1.1.1.exe" : Delta.Stem(ReleaseNumber.Parse(tag.Substring(1)))+".zip.001", state="uploaded", size=100, digest="sha256:"+hash, browser_download_url=tag.StartsWith("launcher-") ? "https://github.com/MikalaiKryvusha/krinik-oblivion-mod-pack/releases/download/launcher-v1.1.1/KrinikOblivionLauncher_1.1.1.exe" : "https://example.invalid/manifest.json" }} };
                var answer = Feed.Parse(KompJson.Write(new[] {
                    release("v8.0.0", other), release(hasPack ? version : "v0.4.0", fp),
                    release(hasLauncher ? "launcher-v1.1.1" : "launcher-v0.4.1", fp) }));
                feed.SetValue(launcher, answer);
                refresh.Invoke(launcher, null);
                var play=(MetalButton)typeof(Launcher).GetField("main", Hidden).GetValue(launcher);
                Check(play.Enabled && play.Visible && play.Text==Ui.T("btn.play"),"Play unavailable");
                if(hasLauncher && hasPack && !plate.BuildButton.Visible){
                    typeof(Launcher).GetMethod("UpdateBuild",Hidden).Invoke(launcher,null);
                    Check(!form.Busy,"stale button dispatched");
                }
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
                        bool blocked = button == plate.BuildButton && hasLauncher;
                        Check(button.Visible == !blocked && link.Bottom <= plate.Height, "single action");
                        if(blocked) {
                            Check(plate.LauncherButton.Top < plate.BuildButton.Top, "priority");
                            Check(!button.Enabled,"blocked focus");
                        } else Check(link.Top>=button.Bottom,"position");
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
                    if(state=="both" && lang==Ui.Lang.Ru) {
                        var about=(MetalButton)typeof(Launcher).GetField("about",Hidden).GetValue(launcher);
                        var dialog=form.Controls.OfType<AboutDialog>().Single();
                        if(Environment.GetEnvironmentVariable("KOMP_CAPTURE_CLOSE")=="1"){
                            CloseFrames.Record(form,dialog,about.PerformClick,args[1]);
                            return;
                        }
                        for(int i=0;i<3;i++){
                            about.PerformClick();
                            Check(dialog.Visible,"about did not open");
                            if(i==2) {
                                // A second bitmap layout must still restore the same frame through the GDI+ fallback.
                                var backing=typeof(PaperDialog).GetField("under",Hidden);
                                var image=(System.Drawing.Bitmap)backing.GetValue(dialog);
                                backing.SetValue(dialog,image.Clone(new System.Drawing.Rectangle(0,0,image.Width,image.Height),
                                    System.Drawing.Imaging.PixelFormat.Format32bppPArgb));
                                image.Dispose();
                            }
                            form.Refresh();
                            var closeTime=System.Diagnostics.Stopwatch.StartNew();
                            if(i==1) typeof(PaperDialog).GetMethod("Escape",Hidden).Invoke(dialog,null);
                            else dialog.Cancel();
                            Console.WriteLine((i==2?"fallback":"close")+" callback ms="+closeTime.Elapsed.TotalMilliseconds);
                            // Allow the normal paint queue to run. CloseFrames independently checks visible pixels.
                            Application.DoEvents();
                            Check(!form.IsDisposed,"window closed during paint");
                            int pending = form.Controls.Cast<Control>().Count(c=>c.Visible && GetUpdateRect(c.Handle,IntPtr.Zero,false));
                            Console.WriteLine("pending child repaints at close: "+pending);
                            foreach(var c in form.Controls.Cast<Control>().Where(c=>c.Visible && GetUpdateRect(c.Handle,IntPtr.Zero,false)))
                                Console.WriteLine("pending: "+c.GetType().Name+" "+c.Text);
                            Check(pending==0,"pending child paints after About");
                            Check(!dialog.Visible && play.Enabled && about.Enabled,"about close");
                        }
                        form.SaveSnapshot(Path.Combine(args[1],"return-"+args[2]+".png"));
                        using(var probe=new System.Drawing.Bitmap(120,120))
                        using(var graphics=System.Drawing.Graphics.FromImage(probe)){
                            graphics.Clear(System.Drawing.Color.Black);
                            typeof(MetalWindow).GetMethod("DrawSheetEdge",Hidden).Invoke(form,new object[]{graphics,120,120});
                            int edge=(int)Math.Round(int.Parse(args[2])/96.0,MidpointRounding.AwayFromZero);
                            for(int x=0;x<120;x++)for(int y=0;y<120;y++)
                                Check((probe.GetPixel(x,y).R>0)==(x<edge||y<edge||x>=120-edge||y>=120-edge),"edge thickness");
                        }
                    }
                    Console.WriteLine(state+" "+lang+" "+string.Join(" ",tags));
                }
            }
        }
        Check(pack.Inspect(root).Status=="installed","changed installation");
    }
}
