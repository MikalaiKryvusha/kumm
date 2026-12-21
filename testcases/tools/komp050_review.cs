// Reuse the launcher stand's two-file pack. All paths are under a fresh test directory.
using System;
using System.IO;
using System.Reflection;
using System.Collections.Generic;
using System.Linq;

class Review050 {
    static object Fixture(string method, params object[] args) =>
        typeof(LauncherChecks).GetMethod(method,BindingFlags.NonPublic|BindingFlags.Static).Invoke(null,args);
    static void Check(bool ok,string name) { if (!ok) throw new Exception(name); }
    static string work;
    static int errors;
    static void Case(string name, Action<string> test) {
        try {
            string root=(string)Fixture("Game",Path.Combine(work,name));
            test(root);
            Console.WriteLine("PASS "+name);
        } catch(Exception ex) {errors++; Console.WriteLine("FAIL "+name+" "+ex.GetBaseException().Message);}
    }
    static KompPlanner Installed(string root) {
        var p=(KompPlanner)Fixture("Pack",root+"-source",root,"0.4.1");
        Fixture("Install",p,root);
        return p;
    }
    static void Receipt(string root,string bad) {
        Installed(root);
        var other=(string)Fixture("Game",root+"-other");
        Installed(other);
        var file=Komp.At(root,Komp.Journal);
        var doc=KompJson.Object(File.ReadAllText(file));
        ((Dictionary<string,object>)KompJson.Arr(doc,"files")[0])["bytes"]="BAD";
        File.WriteAllText(file,KompJson.Write(doc).Replace("\"BAD\"",bad));
        Check(Games.Describe(root).Kind==CopyKind.InvalidJournal && Games.Describe(other).Kind==CopyKind.Krinik,"bad detection");
    }
    static void Undo(string root,bool removed,bool partial) {
        var pack=Installed(root);
        var files=KompPlanner.ReadJournal(root).Files;
        var list=new List<object>();
        var txn=Komp.At(root,Komp.Work);
        Directory.CreateDirectory(txn);
        for(int i=0;i<files.Length;i++) {
            var dst=Komp.At(root,files[i].Path);
            var prior=Path.Combine(txn,i+".previous");
            File.Move(dst,prior);
            if(!removed)File.WriteAllText(dst,"replacement");
            list.Add(new{path=files[i].Path,before=files[i].Sha256,after=Komp.TryHash(dst)});
            if(partial && i==1)File.Replace(prior,dst,null);
        }
        Directory.CreateDirectory(Path.Combine(txn,"0.undo"));
        File.WriteAllText(Komp.At(root,Komp.Pending),KompJson.Write(list));
        var op=new KompInstall(pack);
        Check(op.Recover(new KompGame{Root=root}).Status=="installed","recovery");
        Check(op.Recover(new KompGame{Root=root}).Status=="installed" && Games.PlayEntry(root)!=null,"retry");
    }
    internal static KompPlanner Canonical(KompPlanner pack) {
        string path=Path.Combine(pack.BundleDir,"payload/loader");
        string digest=Komp.Hash(path);
        File.Move(path,Path.Combine(pack.BundleDir,"payload",digest));
        string catalog=Path.Combine(pack.BundleDir,"catalog.json");
        File.WriteAllText(catalog,File.ReadAllText(catalog).Replace("payload/loader","payload/"+digest));
        return KompPlanner.Load(pack.BundleDir);
    }
    static void Repair(string root,bool upgrade,bool modified) {
        var pack=Canonical((KompPlanner)Fixture("Pack",root+"-source",root,"0.4.1"));
        Fixture("Install",pack,root);
        var file=Komp.At(root,Komp.Data+"/Sample.esp");
        if(upgrade)pack=Canonical((KompPlanner)Fixture("Pack",root+"-new",root,"0.5.3"));
        if(modified)File.WriteAllText(file,"edited");else File.Delete(file);
        var u=BuildUpdate.PrepareChoice(null,null,root,pack.BundleDir,pack.BundleDir,"full","ru",null,!upgrade);
        var error=u.Run(new Job(),()=>false,_=>{},"Apply");
        if(modified)Check(error!=null && File.ReadAllText(file)=="edited","overwrote user file");
        else Check(error==null && pack.Inspect(root).Status=="installed",error??"missing");
    }
    static int Main(string[] args) {
        work=args[0];
        Case("overflow",r=>Receipt(r,"9223372036854775808"));
        Case("object",r=>Receipt(r,"{}"));
        Case("fraction",r=>Receipt(r,"2.5"));
        Case("replacement",r=>Undo(r,false,false));
        Case("removal",r=>Undo(r,true,false));
        Case("partial",r=>Undo(r,false,true));
        Case("repair",r=>Repair(r,false,false));
        Case("upgrade",r=>Repair(r,true,false));
        Case("modified",r=>Repair(r,false,true));
        Case("modifiedUpgrade",r=>Repair(r,true,true));
        Case("downgrade",r=>{
            var old=Canonical((KompPlanner)Fixture("Pack",r+"-old",r,"0.5.1"));
            var stale=BuildUpdate.PrepareChoice(null,null,r,old.BundleDir,old.BundleDir,"full","ru",null,false);
            var current=Canonical((KompPlanner)Fixture("Pack",r+"-latest",r,"0.5.3"));
            Fixture("Install",current,r);
            string before=Komp.Hash(Komp.At(r,Komp.Journal));
            var err=stale.Run(new Job(),()=>false,_=>{},"Install");
            Check(err!=null && before==Komp.Hash(Komp.At(r,Komp.Journal)) && current.Inspect(r).Status=="installed","replaced newer pack");
        });
        Case("missingReceiptRow",r=>{
            var original=Canonical((KompPlanner)Fixture("Pack",Path.Combine(r,"Krinik_Oblivion_Mod_Pack_0_4_1"),r,"0.4.1"));
            Fixture("Install",original,r);
            var prior=KompPlanner.ReadJournal(r);
            prior.Files=prior.Files.Where(f=>!f.Path.EndsWith("Sample.esp")).ToArray();
            string journal=Komp.At(r,Komp.Journal);
            File.WriteAllText(journal,Komp.WriteInstalled(prior));
            var before=Komp.Hash(journal);
            var newer=Canonical((KompPlanner)Fixture("Pack",r+"-latest",r,"0.5.3"));
            var stale=BuildUpdate.PrepareChoice(null,null,r,newer.BundleDir,newer.BundleDir,"full","ru",null,false);
            var err=stale.Run(new Job(),()=>false,_=>{},"Install");
            Check(err!=null && before==Komp.Hash(journal),"incomplete receipt accepted");
        });
        Case("badFormat",r=>{
            foreach(var value in new[]{"true","1.4","\"1\""}) {
                try { Delta.Parse("{\"format\":"+value+",\"root\":\"Krinik_1\",\"files\":[]}"); }
                catch(InvalidDataException){continue;}
                throw new Exception("accepted format "+value);
            }
        });
        Case("progress",r=>{
            var job=new Job();
            job.Set(1,2);
            Check(job.Percent==50,"half");
            var worker=System.Threading.Tasks.Task.Run(()=> {
                for(int i=0;i<100000;i++){job.Set(1,2);job.Enter(Job.Stage.Install);}
            });
            while(!worker.IsCompleted) { int n=job.Percent;Check(n>=0 && n<=100,"range"); }
            worker.Wait();
            Check(job.Percent==0,"reset");
        });
        return errors;
    }
}

#if UI
// Only acknowledge the confirmation owned by this disposable form on its own UI thread.
static class RepairWindow {
    delegate bool Visitor(IntPtr h,IntPtr data);
    [System.Runtime.InteropServices.DllImport("user32.dll")] static extern bool EnumThreadWindows(uint id,Visitor callback,IntPtr data);
    [System.Runtime.InteropServices.DllImport("kernel32.dll")] static extern uint GetCurrentThreadId();
    [System.Runtime.InteropServices.DllImport("user32.dll")] static extern IntPtr GetDlgItem(IntPtr h,int id);
    [System.Runtime.InteropServices.DllImport("user32.dll")] static extern IntPtr GetWindow(IntPtr h,int kind);
    [System.Runtime.InteropServices.DllImport("user32.dll")] static extern bool PostMessage(IntPtr h,int code,IntPtr w,IntPtr l);
    static object Field(object obj,string name)=>obj.GetType().GetField(name,BindingFlags.NonPublic|BindingFlags.Instance).GetValue(obj);
    static object Stand(string name,params object[] args)=>typeof(LauncherChecks).GetMethod(name,BindingFlags.NonPublic|BindingFlags.Static).Invoke(null,args);

    [STAThread] static int Main(string[] args) {
        if(!KrinikOblivionLauncher.Dry)return 2;
        string root=(string)Stand("Game",Path.Combine(args[0],"repairUI"));
        string dir=Path.Combine(root,"Krinik_Oblivion_Mod_Pack_0_4_1");
        var pack=Review050.Canonical((KompPlanner)Stand("Pack",dir,root,"0.4.1"));
        Stand("Install",pack,root);
        Games.Choose(root);
        System.Windows.Forms.Application.EnableVisualStyles();
        Ui.Init();
        var launcher=new Launcher();
        using(var form=launcher.Form)
        using(var timer=new System.Windows.Forms.Timer{Interval=25}) {
            form.FormClosed+=(s,e)=>Console.WriteLine("Closed: "+e.CloseReason+" "+Environment.StackTrace);
            AppDomain.CurrentDomain.FirstChanceException+=(s,e)=>{
                if(e.Exception is ObjectDisposedException) Console.WriteLine("Disposed: "+Environment.StackTrace);
            };
            form.ShowInTaskbar=false;
            form.Opacity=0;
            form.Show();
            string missing=Komp.At(root,Komp.Data+"/Sample.esp");
            File.Delete(missing);
            int prompts=0;
            timer.Tick+=(s,e)=>EnumThreadWindows(GetCurrentThreadId(),(h,_)=>{
                if(GetWindow(h,4)==form.Handle && GetDlgItem(h,6)!=IntPtr.Zero && GetDlgItem(h,7)!=IntPtr.Zero) {
                    prompts++;
                    PostMessage(h,0x111,(IntPtr)6,IntPtr.Zero);
                    timer.Stop();
                }
                return true;
            },IntPtr.Zero);
            timer.Start();
            ((MetalButton)Field(launcher,"settings")).PerformClick();
            ((MetalButton)Field(Field(launcher,"setup"),"primary")).PerformClick();
            var limit=DateTime.UtcNow.AddSeconds(MetalWindow.SnapshotMode?2:12);
            while(DateTime.UtcNow<limit && (!File.Exists(missing) || form.Busy)) {
                System.Windows.Forms.Application.DoEvents();
                System.Threading.Thread.Sleep(10);
            }
            Console.WriteLine("Settings repair: prompts="+prompts+" status="+pack.Inspect(root).Status);
            return prompts==1 && !form.Busy && pack.Inspect(root).Status=="installed" ? 0 : 1;
        }
    }
}
#endif

#if UI
// Assign the test thread before WinForms creates any handles. Never switch the input desktop.
static class PrivateDesktop {
    [System.Runtime.InteropServices.DllImport("user32.dll",CharSet=System.Runtime.InteropServices.CharSet.Unicode,SetLastError=true)]
    static extern IntPtr CreateDesktop(string name,IntPtr device,IntPtr mode,uint flags,uint access,IntPtr attributes);
    [System.Runtime.InteropServices.DllImport("user32.dll",SetLastError=true)]
    static extern bool SetThreadDesktop(IntPtr desktop);
    [MTAThread] static int Main(string[] args) {
        try {
            var desktop=CreateDesktop("KompTest"+Guid.NewGuid().ToString("N"),IntPtr.Zero,IntPtr.Zero,0,0x01ff,IntPtr.Zero);
            if(desktop==IntPtr.Zero || !SetThreadDesktop(desktop))
                throw new System.ComponentModel.Win32Exception(System.Runtime.InteropServices.Marshal.GetLastWin32Error());
            Console.WriteLine("Private desktop ready");
            System.Windows.Forms.Application.ThreadException += (sender,e)=>{
                Console.WriteLine("Thread exception: "+e.Exception);
                Environment.Exit(3);
            };
            var entry=args[1]=="FeedWindow"?typeof(FeedWindow):args[1]=="LauncherChecks"?typeof(LauncherChecks):args[1]=="InputChecks"?typeof(InputChecks):typeof(RepairWindow);
            return (int)entry.GetMethod("Main",BindingFlags.Static|BindingFlags.Public|BindingFlags.NonPublic)
                .Invoke(null,new object[]{new[]{args[0]}});
        } catch(Exception ex) {Console.WriteLine(ex.GetBaseException());return 2;}
    }
}
#endif

#if UI
static class InputChecks {
    const BindingFlags Hidden=BindingFlags.Instance|BindingFlags.NonPublic;
    static object Field(object obj,string name)=>obj.GetType().GetField(name,Hidden).GetValue(obj);
    static void Press(System.Windows.Forms.Control c,System.Windows.Forms.Keys key){
        var m=System.Windows.Forms.Message.Create(c.Handle,0x100,(IntPtr)key,IntPtr.Zero);
        if(!c.PreProcessMessage(ref m)) throw new Exception("unhandled "+key);
    }
    static int Main(string[] args) {
        if(!KrinikOblivionLauncher.Dry)return 2;
        System.Windows.Forms.Application.EnableVisualStyles();
        Ui.Init();
        var launcher=new Launcher();
        using(var form=launcher.Form) {
            form.ShowInTaskbar=false;
            form.Opacity=0;
            form.Show();
            int errors=0;
            void Check(bool ok,string label) { Console.WriteLine((ok?"PASS ":"FAIL ")+label); if(!ok)errors++; }
            var parts=(List<MetalButton>)Field(form,"parts");
            int changes=0;
            foreach(var button in parts)button.FontChanged+=(s,e)=>changes++;
            form.Relayout();
            changes=0;
            for(int i=0;i<20;i++)form.Relayout();
            Check(changes==0,"20 relayouts, font changes="+changes);
            var chooser=(ChooserOverlay)Field(launcher,"chooser");
            var list=chooser.List;
            var copies=(List<GameCopy>)Field(launcher,"copies");
            copies.Clear();
            for(int i=0;i<10;i++)copies.Add(new GameCopy{Dir=args[0]+"/copy"+i,Kind=CopyKind.Clean,Fingerprint=new string('a',64)});
            void Open()=>typeof(Launcher).GetMethod("OpenChooser",Hidden).Invoke(launcher,null);
            Open();
            list.Scroll(2000);
            Check((int)Field(list,"top")>0,"scroll control");
            chooser.Close();
            Open();
            Check(list.Selected==0 && (int)Field(list,"top")==0,"reopen at selected copy");
            list.Selected=9;
            chooser.Arrange(form.ClientSize,2f);
            Check((int)Field(list,"top")+list.Height >= (int)typeof(CopyList).GetProperty("Content",Hidden).GetValue(list),"DPI keeps last row visible");
            int selections=0;
            var blank=new CopyList{Size=new System.Drawing.Size(220,180)};
            blank.Items.Add(new CopyList.Item());
            blank.Chosen+=()=>selections++;
            void Double(System.Windows.Forms.MouseButtons button,int y)=>typeof(CopyList).GetMethod("OnMouseDoubleClick",Hidden)
                .Invoke(blank,new object[]{new System.Windows.Forms.MouseEventArgs(button,2,12,y,0)});
            Double(System.Windows.Forms.MouseButtons.Right,15);
            Double(System.Windows.Forms.MouseButtons.Left,175);
            Check(selections==0,"ignore right and blank double click");
            Double(System.Windows.Forms.MouseButtons.Left,15);
            Check(selections==1,"activate actual double-clicked row");
            blank.Dispose();
            chooser.Close();
            var dialog=(SetupDialog)Field(launcher,"setup");
            dialog.OpenForm(true,form.Picture(dialog),form.Zoom,args[0],"full","ru",null,"original",true);
            var language=(PaperSelect)Field(dialog,"language");
            var voice=(PaperSelect)Field(dialog,"voice");
            var rows=(List<ProfileRow>)Field(dialog,"rows");
            Check(language.CanSelect && voice.CanSelect && rows[0].CanSelect,"setup keyboard focus");
            if(language.CanSelect){
                var primary=(MetalButton)Field(dialog,"primary");
                var browse=(PaperButton)Field(dialog,"browse");
                Press(primary,System.Windows.Forms.Keys.Tab);
                Check(form.ActiveControl==browse,"Tab to browse");
                Press(browse,System.Windows.Forms.Keys.Tab);
                Check(form.ActiveControl==language,"Tab to language");
                Press(language,System.Windows.Forms.Keys.Space);
                Press(language,System.Windows.Forms.Keys.Down);
                Press(language,System.Windows.Forms.Keys.Escape);
                Check(dialog.Visible && dialog.Language=="ru","Escape cancels pending language");
                Press(language,System.Windows.Forms.Keys.Enter);
                Press(language,System.Windows.Forms.Keys.Down);
                Press(language,System.Windows.Forms.Keys.Enter);
                Check(dialog.Language=="en" && dialog.Voice=="original","commit language independently");
                Press(language,System.Windows.Forms.Keys.Tab);
                Check(form.ActiveControl==voice,"Tab to voice");
                Press(voice,System.Windows.Forms.Keys.Space);
                Press(voice,System.Windows.Forms.Keys.Up);
                Press(voice,System.Windows.Forms.Keys.Enter);
                Check(dialog.Language=="en" && dialog.Voice=="SynthVoiceRu","commit voice independently");
                Press(voice,System.Windows.Forms.Keys.Tab);
                Check(form.ActiveControl==rows[0],"Tab to profile");
                Press(rows[0],System.Windows.Forms.Keys.Space);
                Check(dialog.Target=="fixed","change profile");
                Press(rows[0],System.Windows.Forms.Keys.Escape);
                Check(!dialog.Visible,"escape setup");
            }
            return errors;
        }
    }
}
#endif

#if UI
static class FeedWindow {
    const BindingFlags Hidden=BindingFlags.Instance|BindingFlags.NonPublic;
    static object Field(object obj,string name)=>obj.GetType().GetField(name,Hidden).GetValue(obj);
    static object Stand(string name,params object[] args)=>typeof(LauncherChecks).GetMethod(name,BindingFlags.NonPublic|BindingFlags.Static).Invoke(null,args);
    static void Check(bool ok,string name){if(!ok)throw new Exception(name);Console.WriteLine("PASS "+name);}
    static int Main(string[] args) {
        if(!KrinikOblivionLauncher.Dry)return 2;
        string root=(string)Stand("Game",Path.Combine(args[0],"feedUI"));
        var pack=Review050.Canonical((KompPlanner)Stand("Pack",root+"-source",root,"0.4.0"));
        Stand("Install",pack,root);
        var before=Komp.Hash(Komp.At(root,Komp.Journal));
        Games.Choose(root);
        System.Windows.Forms.Application.EnableVisualStyles();
        Ui.Init();
        var launcher=new Launcher();
        void Wait() {
            var limit=DateTime.UtcNow.AddSeconds(12);
            do { System.Windows.Forms.Application.DoEvents(); System.Threading.Thread.Sleep(10); }
            while(!(bool)Field(launcher,"feedDone") && DateTime.UtcNow<limit);
            Check((bool)Field(launcher,"feedDone"),"metadata received");
        }
        using(var form=launcher.Form) {
            form.ShowInTaskbar=false;
            form.Opacity=0;
            form.Show();
            Wait();
            var plate=(UpdatePlate)Field(launcher,"plate");
            var play=(MetalButton)Field(launcher,"main");
            Check(plate.BuildButton.Visible && !plate.LauncherButton.Visible,"pack offered first");
            plate.BuildButton.PerformClick();
            Wait();
            Check(!plate.BuildButton.Visible && plate.LauncherButton.Visible && !form.Busy,"new launcher blocks stale pack click");
            plate.LauncherButton.PerformClick();
            Wait();
            Check(!plate.BuildButton.Visible && !plate.LauncherButton.Visible && play.Enabled && !form.Busy,"withdrawn binary blocks stale click");
            typeof(Launcher).GetMethod("ReadFeedAsync",Hidden).Invoke(launcher,null);
            Wait();
            Check(plate.LauncherButton.Visible && !plate.BuildButton.Visible && play.Enabled,"retry without restart");
            Check(before==Komp.Hash(Komp.At(root,Komp.Journal)),"no receipt mutation");
            ((MetalButton)Field(launcher,"feedback")).PerformClick();
            play.PerformClick();
            Check(form.IsDisposed,"dry Play closes the launcher");
        }
        return 0;
    }
}
#endif
