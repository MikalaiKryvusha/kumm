// Load the exact built launcher. The supervisor may terminate only this disposable host.
// Use existing installation progress callbacks to stop after a known disk mutation.
using System;
using System.IO;
using System.Reflection;
using System.Threading;

static class RecoveryStand
{
    const BindingFlags Flags = BindingFlags.Instance | BindingFlags.Static | BindingFlags.NonPublic | BindingFlags.Public;
    static Assembly app;
    static Type T(string name) => app.GetType(name,true);
    static object Call(object owner,string method,params object[] args) =>
        (owner as Type ?? owner.GetType()).GetMethod(method,Flags).Invoke(owner is Type ? null : owner,args);
    static object Member(object owner,string field) => owner.GetType().GetField(field,Flags).GetValue(owner);
    static void Check(bool good,string message) { if(!good) throw new Exception(message); }

    static int Main(string[] args)
    {
        try {
            string root=Directory.GetCurrentDirectory();
            Check(args.Length==4 && File.Exists("fixture-only") &&
                root.StartsWith(args[1]+Path.DirectorySeparatorChar,StringComparison.OrdinalIgnoreCase) &&
                Environment.GetEnvironmentVariable("KRINIK_LAUNCHER_DRY")=="1","stand only");
            string game=Path.Combine(root,"game"), map=Path.Combine(root,"bundle");
            app=Assembly.LoadFile(args[0]);
            Call(T("Ui"),"Init");
            var planner=Call(T("KompPlanner"),"Load",map);
            var installer=Activator.CreateInstance(T("KompInstall"),Flags,null,new object[]{planner},null);
            var state=Call(planner,"Inspect",game,false,false);
            string mode=args[2], status=(string)Member(state,"Status");
            int stop=int.Parse(args[3]);
            if(mode=="install") {
                Check(status=="ready","initial "+status);
                var plan=Call(planner,"Plan",state,"install",File.ReadAllText("profile"),"ru");
                Call(installer,"Apply",state,"install",plan,null);
            } else if(mode=="recover" || mode=="conflict") {
                if(status=="interrupted")
                    Check(Call(T("Games"),"PlayEntry",game)==null,"Play available while pending");
                try {
                    var empty=T("KompPlanner").GetProperty("Empty",Flags).GetValue(null);
                    var recovery=Activator.CreateInstance(T("KompInstall"),Flags,null,new object[]{empty},null);
                    Call(recovery,"Recover",state);
                } catch(TargetInvocationException ex) when(mode=="conflict" && ex.InnerException is InvalidDataException) {
                    Check(File.Exists("game/.komp/transaction/undo.json"),"lost undo after refusal");
                    Console.WriteLine("conflict refused");
                    return 0;
                }
                Check(mode!="conflict","conflict accepted");
            } else {
                var job=Activator.CreateInstance(T("Job"),true);
                var receipt=Call(T("KompPlanner"),"ReadJournal",game);
                var audit=Call(planner,"Verify",game,receipt,job,new Func<bool>(()=>false));
                var clean=(bool)audit.GetType().GetProperty("Clean",Flags).GetValue(audit);
                if(mode=="clean") {
                    Check(clean && status=="installed","not clean: "+status);
                    Console.WriteLine("verified");
                    return 0;
                }
                Check(!clean && status=="incomplete","expected incomplete: "+status);
                long needed=(long)Member(audit,"BackupBytes");
                Console.WriteLine("backup budget "+needed);
                int mutations=0;
                Action<int,int> onStep=(done,total)=>{
                    bool pending=File.Exists("game/.komp/transaction/undo.json");
                    if(pending) mutations++;
                    if(stop<0 || (stop==0 ? pending || done!=(total-1)/2 : !pending || mutations!=stop))return;
                    File.WriteAllText("checkpoint",mutations.ToString());
                    Thread.Sleep(30000);
                    throw new TimeoutException("supervisor missed the checkpoint");
                };
                var plan=Call(installer,"InstallChoice",state,File.ReadAllText("profile"),"ru","original",onStep,audit);
                Check((bool)Member(plan,"Applicable") && stop<0,"missed boundary");
            }
            Console.WriteLine(mode+" "+Member(Call(planner,"Inspect",game,false,false),"Status"));
            return 0;
        } catch(Exception e) {
            if(args[2]=="backup-conflict" && e.GetBaseException() is InvalidDataException) {
                Console.WriteLine("backup conflict refused");
                return 0;
            }
            Console.Error.WriteLine(e.GetBaseException());
            return 2;
        }
    }
}
