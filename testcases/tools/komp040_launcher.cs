// Compile against the shipping launcher sources with /main:LauncherChecks. No game, network or mail.
using System;
using System.IO;
using System.Linq;
using System.Reflection;
using System.Text;
using System.Windows.Forms;
static class LauncherChecks {
    static int errors;
    static void Check(bool ok,string label) { Console.WriteLine((ok?"ok  ":"FAIL ")+label); if(!ok) errors++; }
    static string Put(string root,string path,string content) {
        string file=Path.Combine(root,path);
        Directory.CreateDirectory(Path.GetDirectoryName(file));
        File.WriteAllText(file,content);
        return file;
    }
    const string loader="OblivionRemastered/Binaries/Win64/obse64_loader.exe";
    static string Game(string dir) {
        Directory.CreateDirectory(Path.Combine(dir,Komp.Data));
        Put(dir,Komp.Bootstrap,"game");
        Put(dir,Komp.Shipping,"stand");
        return dir;
    }
    static KompPlanner Pack(string folder,string game,string version) {
        string body="loader "+version,sha=Komp.Hash(Put(folder,"payload/loader",body));
        var art=new {path=loader, source="payload/loader",size=body.Length,sha256=sha};
        var art2=new {path=Komp.Data+"/Sample.esp",source="payload/loader",size=body.Length,sha256=sha};
        var profile=new {id="full",language="ru",launch=loader,artifacts=new[]{"loader","sample"}};
        Put(folder,"catalog.json",KompJson.Write(new {release=version,gameVersion="1.512.105.0",executableSha256=Komp.Hash(Path.Combine(game,Komp.Shipping)),artifacts=new {loader=art,sample=art2},profiles=new[]{profile}}));
        return KompPlanner.Load(folder);
    }
    static void Install(KompPlanner p,string root) {
        var g=p.Inspect(root);
        new KompInstall(p).Apply(g,"install",p.Plan(g,"install","full","ru"),(d,t)=>{});
    }
#if UI
    const BindingFlags Hidden = BindingFlags.Instance | BindingFlags.NonPublic | BindingFlags.Public;
    static object Field(object obj,string name) => obj.GetType().GetField(name,Hidden).GetValue(obj);
    static void Press(object obj) => obj.GetType().GetMethod("OnClick",Hidden).Invoke(obj,new object[]{EventArgs.Empty});
    static void UI(string a,string b,string modern,KompPlanner pack) {
        if(BuildUpdate.GameRunning())throw new Exception("Test requires a closed game");
        // A genuine launcher window, not shown to the user. No Shown event, no release feed.
        foreach(var gameDir in new[]{a,b}) {
            Put(gameDir,"Krinik_Stand/pack/.krinik_unpacked","stand");
            File.Copy(Path.Combine(modern,"catalog.json"),Path.Combine(gameDir,"Krinik_Stand/catalog.json"));
        }
        Games.Choose(a);
        Application.EnableVisualStyles();
        Ui.Init();
        var launcher=new Launcher();
        using(var form=launcher.Form) {
            var handle=form.Handle;
            var setup=(SetupDialog)Field(launcher,"setup");
            var ask=(QuestionDialog)Field(launcher,"ask");
            setup.Browse=initial=>b;
            void OpenRemove() {
                launcher.GetType().GetMethod("SwitchGame",Hidden).Invoke(launcher,new object[]{a});
                Press(Field(launcher,"settings"));
                if(((Control)Field(setup,"folder")).Text!=a) throw new Exception("Settings did not select A");
                var browse=Field(setup,"browse");
                browse.GetType().GetMethod("Activate",Hidden).Invoke(browse,null);
                Press(Field(setup,"remove"));
                DateTime until=DateTime.UtcNow.AddSeconds(12);
                while((bool)Field(launcher,"searching") && DateTime.UtcNow<until) {
                    Application.DoEvents(); System.Threading.Thread.Sleep(10);
                }
                if(Field(ask,"onYes")==null || !((string)Field(ask,"question")).Contains(b)) throw new Exception("Wrong confirmation target");
            }
            OpenRemove();
            Press(Field(ask,"no"));
            Check(pack.Inspect(b).Status=="installed" && pack.Inspect(a).Status=="installed","settings cancel preserves both");
            OpenRemove();
            Press(Field(ask,"yes"));
            DateTime end=DateTime.UtcNow.AddSeconds(12);
            while(form.Busy && DateTime.UtcNow<end) { Application.DoEvents(); System.Threading.Thread.Sleep(10); }
            Check(!form.Busy && pack.Inspect(b).Status=="ready" && pack.Inspect(a).Status=="installed","actual browse B then remove B, preserve A");
            Install(pack,b);
        }
    }
#endif
#if CURRENT
    static void ArchiveTest(string dir) {
        string game=Game(Path.Combine(dir,"zip-game")), source=Path.Combine(dir,"zip-source"), stem="Krinik_Oblivion_Mod_Pack_0_4_0";
        string modern=Path.Combine(source,stem);
        Pack(modern,game,"0.4.0");
        var rel=new Feed.Release { Number=ReleaseNumber.Parse("0.4.0"), Tag="v0.4.0", GameVersion="1.512.105.0", GameFingerprint=Komp.Hash(Path.Combine(game,Komp.Shipping)) };
        using(var stream=new MemoryStream()) {
            using(var zip=new System.IO.Compression.ZipArchive(stream,System.IO.Compression.ZipArchiveMode.Create,true)) {
                foreach(string key in new[]{"catalog.json","payload/loader"}) {
                    using(var f=zip.CreateEntry(stem+"/"+key).Open()) {
                        var content=File.ReadAllBytes(Path.Combine(modern,key));
                        f.Write(content,0,content.Length);
                    }
                }
            }
            byte[] total=stream.ToArray();
            int split=total.Length/2;
            foreach(var part in new[]{total.Take(split).ToArray(),total.Skip(split).ToArray()}) {
                string name=stem+".zip."+(rel.Assets.Count+1).ToString("000");
                File.WriteAllBytes(Path.Combine(source,name),part);
                rel.Assets.Add(new Feed.Asset{Name=name,Sha256=Komp.HashBytes(part),Size=part.Length,Url="http://127.0.0.1:1/"+name});
            }
        }
        Put(game,stem+"/personal.txt","unrelated");
        var task=BuildUpdate.Prepare(rel,game,source,out string why);
        if(task==null)throw new Exception(why);
        task.Target="full"; task.Language="ru";
        string error=task.Run(new Job(),()=>false,_=>{},"Install");
        Check(error==null && KompPlanner.Load(task.BundleDir).Inspect(game).Status=="installed","split ZIP install "+error);
        Check(Directory.GetDirectories(game,stem+".previous-*").Any(p=>File.ReadAllText(Path.Combine(p,"personal.txt"))=="unrelated"),"preserve pre-existing folder on ZIP install");
        Check(File.Exists(Path.Combine(source,stem+".zip.001")) && File.Exists(Path.Combine(source,stem+".zip.002")),"keep local ZIP source");
        string target=Path.Combine(dir,"rollback-dir");
        string original=Put(target,"owner.txt","original");
        bool failed=false;
        try {BuildUpdate.CommitBundle(Path.Combine(dir,"no-staged-source"),target);}
        catch(IOException){failed=true;}
        Check(failed && File.Exists(original) && File.ReadAllText(original)=="original","restore previous directory after failed switch");
        string suffix=Guid.NewGuid().ToString("N");
        string journal=Put(dir,".komp/downloads/rollback-dir.pending",suffix);
        Directory.Move(target,target+".previous-"+suffix);
        BuildUpdate.RecoverBundle(target);
        Check(File.ReadAllText(original)=="original" && !File.Exists(journal),"resume after interruption between moves");
        Put(dir,".komp/downloads/rollback-dir.pending",suffix);
        Directory.Move(target,target+".previous-"+suffix);
        Put(target,"committed.txt","new");
        BuildUpdate.RecoverBundle(target);
        Check(!File.Exists(journal) && File.Exists(Path.Combine(target,"committed.txt")) &&
              File.ReadAllText(Path.Combine(target+".previous-"+suffix,"owner.txt"))=="original","retain both after post-promotion interruption");
    }
#endif
    [STAThread] public static int Main(string[] args) {
        string dir=Directory.CreateDirectory(Path.Combine(args[0],Guid.NewGuid().ToString("N"))).FullName;
        Environment.SetEnvironmentVariable("KRINIK_LAUNCHER_STATE_DIR",Path.Combine(dir,"state"));
        string a=Game(Path.Combine(dir,"a")),b=Game(Path.Combine(dir,"b")),bundle=Path.Combine(dir,"bundle");
        var old=Pack(bundle,a,"0.3.0");
        var pack=Pack(Path.Combine(dir,"modern"),a,"0.4.0");
        Install(old,a);Install(pack,b);
        Check(pack.Inspect(a).Status=="outdated","recognise 0.3");
        Install(pack,a);
        Check(pack.Inspect(a).Status=="installed","upgrade 0.3 to 0.4");
        var delta=new Delta.Manifest{Version="0.4.0",Root="Krinik_Oblivion_Mod_Pack_0_4_0"};
        var file=new FileInfo(Path.Combine(bundle,"payload/loader"));
        delta.Files.Add(new Delta.Entry{Path="payload/loader",Size=file.Length,Sha256=Komp.Hash(file.FullName),Asset="test"});
        string staging=Directory.CreateDirectory(Path.Combine(a,"staging")).FullName;
        var plan=Delta.MakePlan(delta,a,staging,bundle,new Job(),()=>false);
        Check(plan.Seed.Count==1 && plan.Fetch.Count==0,"reuse external KOMP payload");
        string target=Path.Combine(a,loader);
        string previous=Put(a,Komp.Work+"/0.previous",File.ReadAllText(target));
        Put(a,loader,"midway");
        Put(a,Komp.Pending,KompJson.Write(new[]{new{path=loader,before=Komp.Hash(previous),after=Komp.Hash(target)}}));
        Check(pack.Inspect(a).Status=="interrupted","interruption recognised");
        Check(Games.Describe(a).Kind!=CopyKind.Krinik,"no Play on interrupted install");
#if CURRENT
        Check(Games.Describe(a).Kind==CopyKind.Interrupted && Games.PlayEntry(a)==null,"block actual launch while pending");
        var rel=new Feed.Release{Number=ReleaseNumber.Parse("0.4.1")};
        var first=new Feed.Asset{Name="KrinikOblivionLauncher_0.4.1.exe"};
        var alias=new Feed.Asset{Name="KrinikOblivionLauncher.exe"};
        rel.Assets.Add(new Feed.Asset{Name="KrinikOblivionLauncher_0.4.2.exe"});
        Check(SelfUpdate.LauncherAsset(rel)==null,"reject wrong version");
        rel.Assets.Add(alias);Check(SelfUpdate.LauncherAsset(rel)==alias,"legacy alias");
        rel.Assets.Add(first);Check(SelfUpdate.LauncherAsset(rel)==first,"exact name preferred");
        string crashes=Path.Combine(dir,"crashes"),dumps=Path.Combine(dir,"ue4ss"),stamp=Path.Combine(dir,"seen");
        int calls=0;
        Action scan=()=>KrinikOblivionLauncher.ScanCrashes(crashes,dumps,stamp,()=>calls++);
        scan(); Check(calls==0,"empty initial crash list");
        Put(dir,"ue4ss/crash_1.dmp","x");scan();scan();Check(calls==1,"first crash exactly once");
        Put(dir,"seen","legacy");scan();Check(calls==1,"no historical crash prompt");
        Check(typeof(SetupDialog).GetEvent("RemoveRequested").EventHandlerType==typeof(Action<string>),"settings supplies chosen path");
#endif
        new KompInstall(KompPlanner.Empty).Recover(new KompGame{Root=a});
        Check(pack.Inspect(a).Status=="installed","recover without catalog");
#if CURRENT
        Check(Games.PlayEntry(a)==Path.GetFullPath(target),"launch Full through declared loader");
        int starts=0;
        using (var held=new FileStream(Path.Combine(a,".komp/operation.lock"),FileMode.OpenOrCreate,FileAccess.ReadWrite,FileShare.None)) {
            try { KompInstall.Launch(a,path=>{starts++;return true;}); } catch(IOException){}
            Check(starts==0,"cannot launch under transaction lock");
        }
        Check(KompInstall.Launch(a,path=>{starts++;return true;}) && starts==1,"launch after releasing lock");
        var receipt=KompPlanner.ReadJournal(a);
        string kept=File.ReadAllText(Path.Combine(a,Komp.Journal));
        receipt.Launch.Entry=Komp.Bootstrap;
        Put(a,Komp.Journal,Komp.WriteInstalled(receipt));
        Check(Games.PlayEntry(a)==Path.Combine(a,Komp.Bootstrap),"explicit bootstrap");
        string other="OblivionRemastered/Binaries/Win64/alternate.exe";
        Put(a,other,"alternate");
        receipt.Launch.Entry=other;
        Put(a,Komp.Journal,Komp.WriteInstalled(receipt));
        Check(Games.PlayEntry(a)==null,"unowned entry rejected");
        receipt.Files.First(f=>f.Path==loader).Path=other;
        Put(a,Komp.Journal,Komp.WriteInstalled(receipt));
        Check(Games.PlayEntry(a)==Path.GetFullPath(Path.Combine(a,other)),"catalog-owned alternate entry");
        Put(a,Komp.Journal,KompJson.Write(new {profile="full"}));
        Check(Games.Describe(a).Kind==CopyKind.InvalidJournal && Games.PlayEntry(a)==null,"reject incomplete receipt");
        Put(a,Komp.Journal,"broken");
        Check(Games.Describe(a).Kind==CopyKind.InvalidJournal && Games.PlayEntry(a)==null,"reject malformed receipt");
        Put(a,Komp.Journal,kept);
        string c=Game(Path.Combine(dir,"fresh"));
        Put(c,Komp.Pending,"[]");
        Check(Games.Describe(c).Kind==CopyKind.Interrupted,"interrupted before first journal");
        try { new KompInstall(KompPlanner.Empty).Recover(new KompGame {Root=c}); Check(false,"bad undo was accepted"); }
        catch(InvalidDataException) { Check(File.Exists(Path.Combine(c,Komp.Pending)),"preserve malformed undo for diagnosis"); }
#endif
#if UI
        UI(a,b,Path.Combine(dir,"modern"),pack);
#endif
        File.Delete(Path.Combine(b,loader));
        var broken=pack.Inspect(b);
        Check(broken.Status=="incomplete","missing loader");
#if CURRENT
        Check(Games.PlayEntry(b)==null,"do not fall back to vanilla");
#endif
        try {
            var remove=pack.Plan(broken,"remove","clean",null);
            Check(remove.Applicable,"remove when pack-only file is missing");
            if(remove.Applicable)new KompInstall(pack).Apply(broken,"remove",remove,(d,t)=>{});
        } catch(InvalidOperationException ex){Check(false,ex.Message);}
        Check(pack.Inspect(b).Status=="ready" && pack.Inspect(a).Status=="installed","only B removed");
        Put(a,loader,"owner edit");
        var modified=pack.Inspect(a);
        try { Check(!pack.Plan(modified,"remove","clean",null).Applicable,"preserve modified files"); }
        catch(InvalidOperationException){Check(true,"blocked modified files");}
#if CURRENT
        if(!BuildUpdate.GameRunning()) ArchiveTest(dir);
        else throw new Exception("Archive tests require the game closed");
#endif
        return errors;
    }
}
