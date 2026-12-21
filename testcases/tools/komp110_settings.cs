// Plan 150. Compile together with the actual installer, only on disposable folders.
using System;
using System.IO;
using System.Linq;
using System.Text;
using System.Collections.Generic;

static class SettingsChecks
{
    static string work, game, path;
    static int checks;
    static void Check(bool ok, string description)
    {
        if (!ok) throw new Exception(description);
        ++checks;
        Console.WriteLine("OK " + description);
    }
    static string Put(string where, string relative, string body)
    {
        var file = Path.Combine(where, relative);
        Directory.CreateDirectory(Path.GetDirectoryName(file));
        File.WriteAllText(file, body);
        return file;
    }
    static KompPlanner Pack(string version, string rules)
    {
        var folder = Path.Combine(work, Guid.NewGuid().ToString("N"));
        var sha = Komp.Hash(Put(folder, "payload/demo", "demo"));
        var artifacts = new Dictionary<string,object>();
        artifacts["common"] = new { path=Komp.Data+"/Demo.esp", source="payload/demo", size=4, sha256=sha };
        artifacts["bar"] = new { path=SettingsEdit.Plugin, source="payload/demo", size=4, sha256=sha };
        var profiles = from id in new[] {"fixed", "full"} from language in new[] {"en", "ru"}
            select new {id, language, launch=Komp.Bootstrap, artifacts=id=="full" ? new[] {"common","bar"} : new[] {"common"}};
        var obj = new Dictionary<string,object> {
            ["release"]=version, ["artifacts"]=artifacts, ["profiles"]=profiles.ToArray(),
            ["executableSha256"]=Komp.Hash(Path.Combine(game,Komp.Shipping)) };
        if (rules!=null) obj["configEdits"]=KompJson.Object(rules)["configEdits"];
        Put(folder, "catalog.json", KompJson.Write(obj));
        return KompPlanner.Load(folder);
    }
    static void Apply(KompPlanner planner, string edition, string lang, Action<int,int> progress=null)
    {
        var current = planner.Inspect(game);
        var plan = planner.Plan(current,"install",edition,lang);
        new KompInstall(planner).Apply(current,"install",plan,progress);
    }
    static void Reject(Action action, string message)
    {
        try { action(); } catch(InvalidDataException) { Check(true,message); return; }
        throw new Exception("accepted " + message);
    }
    static void Main(string[] args)
    {
        work = Path.GetFullPath(args[0]);
        if (!File.Exists(Path.Combine(work,"fixture-only")) || !KrinikOblivionLauncher.Dry)
            throw new Exception("isolated fixture required");
        string rules = File.ReadAllText(args[1]);
        var rule = SettingsEdit.Read(KompJson.Object(rules)).Single();
        foreach (var lang in new[] {"en", "ru"})
        {
            game = Path.Combine(work, lang);
            Put(game, Komp.Shipping, "test");
            Put(game, Komp.Bootstrap, "game");
            Directory.CreateDirectory(Path.Combine(game, Komp.Data));
            path = Path.Combine(game, SettingsEdit.Target);
            var prior = Pack("0.4.0", null);
            var next = Pack("0.4.1", rules);
            Apply(prior, "full", lang);
            Check(!File.Exists(path), lang + " old release ignores settings");
            string before = "\uFEFF; Quickbar\r\n[msprsdk]\r\nSchema=1\r\n[values]\r\nbNumbers=0\nScale=127\r\n  bHideSheathed = 1  ; custom\r\n[other]\nbHideSheathed=1";
            string after = before.Replace(" = 1  ;", " = 0  ;");
            Put(game, SettingsEdit.Target, before);
            string originalHash = Komp.Hash(path);
            string oldJournal = Komp.Hash(Komp.At(game, Komp.Journal));
            bool interrupted = false;
            try {
                Apply(next,"full",lang,(done,total)=>{
                    if (!interrupted && File.Exists(Komp.At(game,Komp.Pending)) && Komp.Hash(path)!=originalHash)
                    { interrupted=true; throw new IOException("injected abort"); }
                });
            } catch(IOException ex) when(ex.Message=="injected abort") {}
            Check(interrupted && Komp.Hash(path)==originalHash && Komp.Hash(Komp.At(game,Komp.Journal))==oldJournal,
                  lang+" config and receipt rolled back");
            Apply(next,"full",lang);
            Check(File.ReadAllBytes(path).SequenceEqual(Encoding.UTF8.GetBytes(after)), lang+" only the requested byte changed");
            Check(KompPlanner.ReadJournal(game).AppliedEdits.SequenceEqual(new[]{rule.Id}), lang+" one history entry");
            Put(game, SettingsEdit.Target, before);
            Apply(next,"fixed",lang);
            Apply(next,"full",lang=="ru"?"en":"ru");
            Apply(Pack("0.4.2",rules),"full",lang);
            Check(Komp.Hash(path)==originalHash,lang+" manual change survives edition, language and next release");
            var second=Pack("0.4.3",rules.Replace(rule.Id,"quickbar.numbers.1").Replace("bHideSheathed","bNumbers").Replace("\"value\": 0","\"value\": 1"));
            Apply(second,"full",lang);
            Check(File.ReadAllBytes(path).SequenceEqual(Encoding.UTF8.GetBytes(before.Replace("bNumbers=0","bNumbers=1"))),lang+" second rule, different key");
            string bad="[values]\nbHideSheathed=0\nbHideSheathed=1";
            Put(game,SettingsEdit.Target,bad);
            Reject(()=>Apply(Pack("0.4.4",rules.Replace(rule.Id,"test.ambiguous")),"full",lang),lang+" duplicate key");
            Check(File.ReadAllText(path)==bad && KompPlanner.ReadJournal(game).Version=="0.4.3",lang+" invalid file preserved");
            game = Path.Combine(work,"clean-"+lang);
            Put(game, Komp.Shipping, "test");
            Put(game, Komp.Bootstrap, "game");
            Directory.CreateDirectory(Path.Combine(game,Komp.Data));
            path=Path.Combine(game,SettingsEdit.Target);
            Apply(next,"fixed",lang);
            Check(!File.Exists(path),lang+" clean Fixed untouched");
            Apply(next,"full",lang);
            Check(File.ReadAllText(path)=="[msprsdk]\r\nSchema=1\r\n[values]\r\nbHideSheathed=0\r\n",lang+" missing file created once");
            if (new Version(BuildInfo.LauncherVersion) > new Version("0.4.1")) {
                var journal=Komp.At(game,Komp.Journal);
                var legacy=KompJson.Object(File.ReadAllText(journal));
                legacy.Remove("appliedConfigEdits");
                legacy.Remove("voice");
                Put(game,Komp.Journal,KompJson.Write(legacy));
                Put(game,SettingsEdit.Target,before);
                var state = next.Inspect(game);
                Console.WriteLine("OBSERVED "+lang+" same release 0.4.1: status="+state.Status+
                    " required="+next.SettingsChanges.Count()+" recorded="+state.Installed.AppliedEdits.Length);
#if QUALITY159
                {
                    Check(state.Status=="incomplete" && next.PendingEdits(state.Installed)==1,lang+" detect missing history at equal version");
                    string Verify(bool ask) {
                        var update=BuildUpdate.PrepareChoice(null,null,game,next.BundleDir,next.BundleDir,"full",lang,null,true);
                        update.VerifyInstalled=true;
                        bool prompt=false;
                        var error=update.Run(new Job(),()=>false,_=>{},"Verify",(b,n,w)=>{ prompt=true; return b==0 && n==0 && !w; });
                        Check(prompt==ask,lang+" settings-only confirmation "+ask+" "+error);
                        return error;
                    }
                    Check(Verify(true)==null && next.Inspect(game).Status=="installed" && Komp.Hash(path)==originalHash,lang+" reconcile same recipe without overwriting manual setting");
                    var stamp=File.GetLastWriteTimeUtc(journal);
                    Check(Verify(false)==null && File.GetLastWriteTimeUtc(journal)==stamp,lang+" no-op same release");
                    Put(game,Komp.Journal,KompJson.Write(legacy));
                    File.Delete(path);
                    Check(Verify(true)==null && File.ReadAllText(path).Contains("bHideSheathed=0"),lang+" missing default repaired");
                    Put(game,Komp.Journal,KompJson.Write(legacy));
                    Put(game,SettingsEdit.Target,before);
                }
#endif
                Apply(Pack("0.5.0",rules),"full",lang);
                Check(Komp.Hash(path)==originalHash,lang+" preserve ambiguous legacy override");
                Apply(Pack("0.5.3",rules),"full",lang);
                Check(Komp.Hash(path)==originalHash,lang+" preserve legacy override on retry");
            }
        }
        Check(Encoding.UTF8.GetString(rule.Apply(Encoding.UTF8.GetBytes("[values]\nScale=110\n")))==
            "[values]\nbHideSheathed=0\nScale=110\n","missing key inserted in values");
        Reject(()=>Pack("0.4.1",rules.Replace("mspr.quickbar","../Engine.ini")),"unknown path");
        Reject(()=>Pack("0.4.1",rules.Replace("setBooleanOnce","run")),"unknown operation");
        Reject(()=>Pack("0.4.1",rules.Replace("\"value\": 0","\"value\": 2")),"out of range");
        string entry=KompJson.Write(KompJson.Arr(KompJson.Object(rules),"configEdits")[0]);
        Reject(()=>Pack("0.4.1","{\"configEdits\":["+entry+","+entry+"]}"),"duplicate id");
        Console.WriteLine("PASS "+checks);
    }
}
