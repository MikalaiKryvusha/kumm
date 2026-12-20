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
    static bool Confirm(long bytes,int count,bool whole){
        Console.WriteLine("proposal "+bytes+" bytes, "+count+" files, full="+whole);
        return !whole && bytes>0 && bytes<500000000;
    }
    static string Apply(object update) {
        return (string)Call(update,"Run",Job(),new Func<bool>(()=>false),new Action<bool>(x=>{}),"Install",new Func<long,int,bool,bool>(Confirm));
    }
    static int Main(string[] args) {
        lib=Assembly.LoadFile(args[0]);
        string root=Directory.GetCurrentDirectory(), game=Path.Combine(root,"game"),old=Path.Combine(root,"old");
        if(!File.Exists(Path.Combine(root,"fixture-only")) || !root.StartsWith(args[1]+Path.DirectorySeparatorChar,StringComparison.OrdinalIgnoreCase))return 2;
        Run("Ui","Init");
        string first=Apply(Run("BuildUpdate","PrepareLocal",game,old,args[2],args[3]));
        Check(first==null,"initial "+args[4]+" "+args[2]+" "+args[3]+" "+first);
        object feed=Run("Feed","Parse",File.ReadAllText("release.json"));
        object release=Member(feed,"Build");
        Func<object> prepare=()=>Run("BuildUpdate","Prepare",release,game,old,null);
        var pending=prepare();
        string issue=Apply(pending);
        Console.WriteLine("interruption "+issue);
        Check(issue!=null && (string)Member(Run("KompPlanner","ReadJournal",game),"Version")==args[4],"old install on dropped connection");
        string retry=Apply(prepare());
        Check(retry==null,"resumed transfer "+retry);
        object saved=Run("KompPlanner","ReadJournal",game);
        Check((string)Member(saved,"Profile")==args[2] && (string)Member(saved,"Language")==args[3] && (string)Member(saved,"Version")==args[5],"retained profile and language");
        string map=Path.Combine(game,args[6]);
        var p=Run("KompPlanner","Load",map);
        var state=Call(p,"Inspect",game,false,false);
        Check((string)Member(state,"Status")=="installed","full inspection");
        Check((string)Run("Launcher","InstalledMap",game,old)==map,"matching manifest detected");
        return 0;
    }
}
