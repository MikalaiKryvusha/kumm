// Stand only. Compile with the actual launcher sources. Never start a game.
// [NOT-TESTED] Live player state is outside this disposable test.
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using System.Security.Cryptography;

static class SwitchD9
{
    static string root;
    static string game;
    const string UserSetting="OblivionRemastered/Binaries/Win64/ue4ss/UE4SS-settings.ini";
    static string retained;
    static int sequence;
    static string voice="original";
    static DriveInfo trialDisk;
    static void CheckSpace()
    {
        // Check before every subsequent stage. The d9 voice profile's largest object is under 1.4 GiB.
        if (trialDisk!=null) Check(trialDisk.AvailableFreeSpace >= (122L<<30),"insufficient free space");
    }
    static readonly HashSet<string> previous = new HashSet<string>(StringComparer.OrdinalIgnoreCase);
    static string At(string p) => Komp.At(game,p);
    static void Check(bool good,string reason) { if (!good) throw new InvalidDataException(reason); }

    static string Digest(string path)
    {
        using (var h = SHA256.Create())
        using (var f = File.OpenRead(path))
            return BitConverter.ToString(h.ComputeHash(f)).Replace("-","").ToLowerInvariant();
    }

    static void Verify(KompPlanner planner,string edition,string lang)
    {
        var before = File.ReadAllBytes(At(Komp.Journal));
        Check(before.SequenceEqual(File.ReadAllBytes(At(Komp.JournalCopy))),"journal pair");
        var state=planner.Inspect(game);
        var r=state.Installed;
        // Inspect compares against stock bytes. The repair plan must classify only the
        // deliberate override as owned, as in komp056_settings.py S1.
        Check(state.Status==(retained==null?"installed":"incomplete") && r.RecipeId==planner.RecipeId && r.Profile==edition &&
              r.Language==lang && r.Voice==voice,"identity " + state.Status);
        var profile=planner.Profile(edition,lang,voice);
        Check(r.Launch.Entry==(profile.Launch??Komp.Bootstrap) && r.Launch.Arguments.SequenceEqual(profile.Arguments),"launch");
        var want=planner.Payload(edition,lang,voice).ToDictionary(x=>x.Path,StringComparer.OrdinalIgnoreCase);
        var seen=r.Files.ToDictionary(x=>x.Path,StringComparer.OrdinalIgnoreCase);
        Check(seen.Count==want.Count,"count");
        foreach(var file in want.Values)
        {
            bool custom = retained!=null && file.Path==UserSetting;
            Check(seen[file.Path].Sha256==file.Sha256 && Digest(At(file.Path))==(custom?retained:file.Sha256),"wrong bytes " + file.Path);
        }
        if(retained!=null)
        {
            Check(Digest(At(UserSetting))==retained,"lost manual change");
            var setting=seen[UserSetting];
            Check(!setting.Bytes.HasValue && !setting.WriteTime.HasValue,"manual setting metadata");
            var plan=planner.PlanVoice(state,"install",edition,lang,voice);
            Check(plan.Applicable && plan.Operations.Where(x=>x.Kind!="keep")
                .All(x=>x.Kind=="own" && x.Path==UserSetting)
                && plan.Operations.Count(x=>x.Kind=="own")==1,"unexpected repair plan");
            Console.WriteLine("MANUAL single preserved override, unrelated files exact");
        }
        foreach(var path in previous.Except(want.Keys,StringComparer.OrdinalIgnoreCase))
            Check(!File.Exists(At(path)) || File.ReadAllText(At(path))=="fixture original","unexpected residue " + path);
        previous.Clear();
        previous.UnionWith(want.Keys);
        Check(File.ReadAllText(At("outside.txt"))=="untouched","foreign file");
        Check(!File.Exists(At(Komp.Pending)),"unresolved journal");
        File.WriteAllBytes(Path.Combine(root,"receipt_"+(++sequence)+"_"+edition+"_"+lang+".json"),before);
        Console.WriteLine("VERIFIED {0} {1}/{2} {3} files",r.RecipeId.Substring(0,12),edition,lang,seen.Count);
    }

    static void Switch(KompPlanner plan,string edition,string lang,bool interrupt=false)
    {
        var state=plan.Inspect(game);
        bool fired=false;
        try
        {
            CheckSpace();
            var result=new KompInstall(plan).InstallChoice(state,edition,lang,voice,(done,total)=>{
                CheckSpace();
                if(interrupt && File.Exists(At(Komp.Pending)) && done<total) {
                    fired=true;
                    throw new OperationCanceledException("test: interrupt inside commit");
                }
            });
            Check(result.Applicable,"conflicts " + string.Join(" ",result.Operations.Where(x=>x.Kind=="conflict").Select(x=>x.Path)));
            Check(!interrupt,"no interruption observed");
        }
        catch(OperationCanceledException) when(fired)
        {
            Console.WriteLine("INTERRUPTED while the transaction was pending");
            return;
        }
        Verify(plan,edition,lang);
    }

    static int Main(string[] args)
    {
        try { Run(args); return 0; }
        catch(Exception ex) { Console.Error.WriteLine(ex); return 1; }
    }

    static void Run(string[] args)
    {
        root=Path.GetFullPath(args[0]);
        Check(KrinikOblivionLauncher.Dry && Path.GetFullPath(Environment.CurrentDirectory)==root &&
              File.Exists(Path.Combine(root,"fixture-only")),"isolated root required");
        game=Path.Combine(root,"replica");
        Check(!Directory.Exists(game),"refuse existing installation");
        var old=KompPlanner.Load(args[1]);
        var next=KompPlanner.Load(args[2]);
        var lang=args[3];
        var edition=args[4];
        Check(old.RecipeId==args[5] && next.RecipeId==args[6],"unexpected source");
        Directory.CreateDirectory(At(Komp.Data));
        if(args[7]=="altar")
        {
            Check(lang=="ru" && edition=="full","altar trial profile");
            voice="SynthVoiceRu";
            trialDisk=new DriveInfo(Path.GetPathRoot(root));
            CheckSpace();
            Check(Delta.CanShare(args[1],game) && Delta.CanShare(args[2],game),"same-volume sharing required");
        }
        Directory.CreateDirectory(Path.GetDirectoryName(At(Komp.Shipping)));
        File.Copy(Path.Combine(root,"runtime.bin"),At(Komp.Shipping));
        File.WriteAllText(At(Komp.Bootstrap),"inert test file");
        File.WriteAllText(At(Komp.Data+"/AltarDeluxe.esp"),"required file witness");
        File.WriteAllText(At("outside.txt"),"untouched");
        foreach(var e in new[]{old,next})
            foreach(var item in e.Payload("full",lang,voice).Where(f=>f.Original!=null))
            {
                Directory.CreateDirectory(Path.GetDirectoryName(At(item.Path)));
                File.WriteAllText(At(item.Path),"fixture original");
            }
        Switch(old,edition,lang);
        var journal=Digest(At(Komp.Journal));
        Switch(next,edition,lang,true);
        Check(Digest(At(Komp.Journal))==journal,"old receipt not restored");
        Verify(old,edition,lang);
        if(args[7]=="custom")
        {
            var file=At(UserSetting);
            Check(File.Exists(file) && new FileInfo(file).Length < (1<<20),"expected private settings copy");
            // Replace the directory entry, never edit a possibly shared payload in place.
            File.Delete(file);
            File.WriteAllText(file,"; manual choice on a disposable stand\r\n");
            retained=Digest(file);
        }
        Switch(next,edition,lang);
        Switch(next,edition,lang);
        if(args[7]=="altar")
        {
            Switch(old,edition,lang);
            return;
        }
        if(edition=="fixed") Switch(next,"full",lang);
        Switch(next,"fixed",lang);
    }
}
