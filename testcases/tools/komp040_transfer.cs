// Bind the actual shipped update methods. Only pass the isolated test tree to the installer.
using System;
using System.IO;
using System.Reflection;
using System.Collections;
using System.Collections.Generic;

class LocalTransfer {
    const BindingFlags Flags=BindingFlags.Public | BindingFlags.NonPublic | BindingFlags.Static | BindingFlags.Instance;
    static Assembly lib;
    static Type T(string name)=>lib.GetType(name,true);
    static object Run(string type,string method,params object[] args)=>T(type).GetMethod(method,Flags).Invoke(null,args);
    static object Member(object obj,string field)=>obj.GetType().GetField(field,Flags).GetValue(obj);
    static object Call(object obj,string method,params object[] args)=>obj.GetType().GetMethod(method,Flags).Invoke(obj,args);
    static void Check(bool success,string text){if(!success)throw new Exception(text);Console.WriteLine("OK "+text);}
    static object Job()=>Activator.CreateInstance(T("Job"),true);
    static bool decline;
    static int approvals = int.MaxValue;
    static long limit = long.Parse(Environment.GetEnvironmentVariable("KOMP_TRANSFER_LIMIT") ?? "499999999");
    static bool Confirm(long bytes,int count,bool whole){
        Console.WriteLine("proposal "+bytes+" bytes, "+count+" files, full="+whole);
        File.AppendAllText("offers.txt",bytes+Environment.NewLine);
        return !decline && !whole && bytes>=0 && bytes<=limit && approvals-->0;
    }
    static string Apply(object update) {
        var answer=(string)Call(update,"Run",Job(),new Func<bool>(()=>false),new Action<bool>(x=>{}),"Install",new Func<long,int,bool,bool>(Confirm));
        if(answer!=null)Console.WriteLine("answer "+answer);
        var aside=update.GetType().GetProperty("PutAside",Flags)?.GetValue(update) as string[];
        if(aside!=null && aside.Length>0)Console.WriteLine("puts aside "+string.Join(" ",aside));
        Console.WriteLine("asked for "+update.GetType().GetProperty("RequiredSpace",Flags)?.GetValue(update)+" bytes of free space");
        return answer;
    }
    static int Main(string[] args) {
        Console.SetOut(new StreamWriter(Console.OpenStandardOutput(),new System.Text.UTF8Encoding(false)){AutoFlush=true});
        lib=Assembly.LoadFile(args[0]);
        string root=Directory.GetCurrentDirectory(), game=Path.Combine(root,"game"),old=Path.Combine(root,"old");
        if(!File.Exists(Path.Combine(root,"fixture-only")) || !root.StartsWith(args[1]+Path.DirectorySeparatorChar,StringComparison.OrdinalIgnoreCase))return 2;
        Run("Ui","Init");
        string mode=args.Length>7?args[7]:"legacy";
        if(mode=="legacy" || mode=="old") {
            string first=Apply(Run("BuildUpdate","PrepareLocal",game,old,args[2],args[3]));
            Check(first==null,"initial "+args[4]+" "+args[2]+" "+args[3]+" "+first);
            if(mode=="old") return 0;
        }
        string mapOwner=T("KompPlanner").GetMethod("InstalledMap",Flags)!=null ? "KompPlanner" : "Launcher";
        object feed=Run("Feed","Parse",File.ReadAllText("release.json"));
        object release=Member(feed,"Build");
        var actual=Run("Games","ReadFingerprint",game);
        Func<object> prepare=()=>Run("BuildUpdate","Prepare",release,game,old,null);
        if(mode=="profile") {
            string action=args[8], voice=args[9], mapDir=Path.Combine(game,args[6]);
            // Only a cold run with the selected catalogue's byte ceiling may exceed the update cap.
            if(action=="cold" && args.Length==11)limit=long.Parse(args[10]);
            if(action=="offline" && args.Length==11)limit=0;
            decline=action=="decline";
            object request;
            if(action=="cold" || action=="oldclient" || action=="unsupported") {
                request=prepare();
                request.GetType().GetField("Target",Flags).SetValue(request,args[2]);
                request.GetType().GetField("Language",Flags).SetValue(request,args[3]);
                if(action!="oldclient")request.GetType().GetField("Voice",Flags).SetValue(request,voice);
            } else if(action=="paired") {
                request=Run("BuildUpdate","PrepareChoice",null,actual,
                            game,mapDir,mapDir,args[2],args[3],null,File.Exists(Path.Combine(game,".komp","installation.json")));
            } else {
                var here=Path.Combine(root,"Krinik_previous");
                var found=(string)Run(mapOwner,"InstalledMap",game,here);
                Check(found==mapDir,"installed map resolved");
                request=Run("BuildUpdate","PrepareChoice",action=="offline"?null:feed,actual,
                            game,found,here,args[2],args[3],voice,true);
            }
            if (action=="verify")request.GetType().GetField("VerifyInstalled",Flags).SetValue(request,true);
            string error=Apply(request);
            if(action=="unsupported"){
                Check(error!=null && error.Contains((string)Run("Ui","T","u.operations")),"unsupported action blocked before ZIP: "+error);
                return 0;
            }
            if(action!="oldclient") File.WriteAllText("space.txt",request.GetType().GetProperty("RequiredSpace",Flags).GetValue(request).ToString());
            if(decline)Check(error==(string)T("BuildUpdate").GetField("DECLINED",Flags).GetValue(null),"declined");
            else if(action=="reject")Check(error!=null,"mismatched release refused");
            else Check(error==null,action+" "+args[2]+" "+args[3]+" "+voice+" "+error);
            return 0;
        }
        if (mode!="legacy") Check((bool)Member(release,"VoiceChoices"),"independent choices from release");
        if(mode=="cold" || mode=="voice" || mode=="offline" || mode=="remove") {
            string folder=Path.Combine(game,args[6]);
            if(mode=="remove") {
                var planner=Run("KompPlanner","Load",folder);
                var current=Call(planner,"Inspect",game,false,false);
                var plan=Call(planner,"Plan",current,"remove","clean","en");
                object installer=Activator.CreateInstance(T("KompInstall"),Flags,null,new object[]{planner},null);
                Call(installer,"Apply",current,"remove",plan,null);
                Check(Run("KompPlanner","ReadJournal",game)==null,"removed");
                return 0;
            }
            string voice=mode=="voice"?"SynthVoiceRu":"original";
            Func<object> choice=()=>{
                if(mode!="cold") return Run("BuildUpdate","PrepareChoice",mode=="offline"?null:feed,actual,game,folder,old,"fixed","en",voice,true);
                var u=Run("BuildUpdate","Prepare",release,game,root,null);
                foreach(var field in new[]{"Target","Language","Voice"})
                    u.GetType().GetField(field,Flags).SetValue(u,field=="Target"?"fixed":field=="Language"?"en":voice);
                return u;
            };
            if(mode=="voice") {
                decline=true;
                var error=Apply(choice());
                Check(error==(string)T("BuildUpdate").GetField("DECLINED",Flags).GetValue(null),"declined before payload");
                Check((string)Member(Run("KompPlanner","ReadJournal",game),"Voice")=="original","old voice after decline");
                decline=false;
            }
            var result=Apply(choice());
            Check(result==null,mode+" "+result);
            Check((string)Member(Run("KompPlanner","ReadJournal",game),"Voice")==voice,"voice "+voice);
            return 0;
        }
        if(mode=="refuse-space") {
            string error=Apply(prepare());
            Console.WriteLine("answer "+error);
            Check(error!=null && error.StartsWith(((string)Run("Ui","T","box.space")).Split('{')[0]),"refused for want of space");
            Check((string)Member(Run("KompPlanner","ReadJournal",game),"Version")==args[4],"the old installation is still the installed one");
            return 0;
        }
        if(mode=="refuse-file") {
            string error=Apply(prepare());
            Check(error!=null && (string)Member(Run("KompPlanner","ReadJournal",game),"Version")==args[4],"refused, the old installation is still the installed one");
            return 0;
        }
        if(mode=="refuse-extra") {
            approvals=1;
            string error=Apply(prepare());
            Check(error!=null && approvals==-1,"declined extra transfer after bad checksum");
            return 0;
        }
        if(mode!="fixed" && mode!="upgrade") {
            string issue=Apply(prepare());
            Console.WriteLine("interruption "+issue);
            Check(issue!=null && (string)Member(Run("KompPlanner","ReadJournal",game),"Version")==args[4],"old install on dropped connection");
        }
        string retry=Apply(prepare());
        Check(retry==null,"completed transfer "+retry);
        object saved=Run("KompPlanner","ReadJournal",game);
        Check((string)Member(saved,"Profile")==args[2] && (string)Member(saved,"Language")==args[3] && (string)Member(saved,"Version")==args[5],"retained profile and language");
        string map=Path.Combine(game,args[6]);
        var p=Run("KompPlanner","Load",map);
        var state=Call(p,"Inspect",game,false,false);
        // KOMP_KEPT: a settings file of the player stays, so the full inspection does not find the pack as it was delivered.
        Check((string)Member(state,"Status")==(Environment.GetEnvironmentVariable("KOMP_KEPT")==null?"installed":"incomplete"),"full inspection");
        Check((string)Run(mapOwner,"InstalledMap",game,old)==map,"matching manifest detected");
        return 0;
    }
}
