// Invoke the production transaction in an isolated game. One process per step tests persisted state.
using System;
using System.IO;
using System.Reflection;
using System.Collections.Generic;

class Test262
{
    const BindingFlags All = BindingFlags.Public | BindingFlags.NonPublic | BindingFlags.Static | BindingFlags.Instance;
    static object Call(object owner, string name, params object[] args) =>
        (owner as Type ?? owner.GetType()).GetMethod(name, All).Invoke(owner is Type ? null : owner, args);
    static object Field(object obj, string name) => obj.GetType().GetField(name, All).GetValue(obj);
    static void Need(bool pass, string message) { if (!pass) throw new Exception(message); }

    [STAThread] static void Main(string[] args)
    {
        Need(File.Exists("fixture-only") && Environment.GetEnvironmentVariable("KRINIK_LAUNCHER_DRY") == "1", "fixture only");
        var root = Directory.GetCurrentDirectory();
        var assembly = Assembly.LoadFile(args[0]);
        Type T(string name) => assembly.GetType(name, true);
        Call(T("Ui"), "Init");
        var planner = Call(T("KompPlanner"), "Load", args[1]);
        var tx = Activator.CreateInstance(T("KompInstall"), All, null, new object[] { planner }, null);
        var game = Call(planner, "Inspect", root, false, false);
        var saved = Field(game, "Installed");
        string mode = args[2], language = args[3], voice = args[4];
        if (mode == "verify")
        {
            Need((string)Field(game, "Status") == "installed", "restart failed");
            var audit = Call(planner, "Verify", root, saved, Activator.CreateInstance(T("Job"), true), new Func<bool>(() => false));
            Need((bool)audit.GetType().GetProperty("Clean", All).GetValue(audit), "verification failed");
            return;
        }
        bool remove = mode == "remove" || mode == "bad-backup";
        if (remove)
        {
            var plan = Call(planner, "Plan", game, "remove", "clean", language);
            Need((bool)Field(plan, "Applicable") == (mode == "remove"), "unexpected removal plan");
            if (mode == "remove") Call(tx, "Apply", game, "remove", plan, null);
            return;
        }
        var files = Call(planner, "Payload", "fixed", language, voice);
        var bytes = Call(T("KompPlanner"), "StagingBytes", root, args[1], files, saved, new HashSet<string>());
        Console.WriteLine("stage " + bytes);
        bool injected = false;
        Action<int,int> progress = (done, total) => {
            if (mode == "interrupt" && !injected && File.Exists(".komp/transaction/undo.json") &&
                File.Exists(".komp/originals/" + args[5]) && File.GetLastWriteTimeUtc(args[5]).Year > 2001)
            {
                injected = true;
                throw new IOException("stop after replacement");
            }
        };
        try
        {
            var plan = Call(tx, "InstallChoice", game, "fixed", language, voice, progress, null);
            Need(mode != "interrupt" && (bool)Field(plan, "Applicable") == (mode != "conflict"), "unexpected install result");
            foreach (var op in (Array)Field(plan, "Operations"))
                if ((string)Field(op, "Path") == args[5])
                    Console.WriteLine("target " + Field(op, "Kind"));
        }
        catch (TargetInvocationException ex) when (injected && ex.InnerException.Message == "stop after replacement")
        {
            Need(!File.Exists(".komp/transaction/undo.json"), "pending rollback");
            Console.WriteLine("rolled back");
        }
    }
}
