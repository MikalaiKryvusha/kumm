using System;
using System.IO;
using System.Reflection;
static class UpdateStand {
    [STAThread] static int Main(string[] args) {
        if(args.Length!=2 || !File.Exists("fixture-only"))return 97;
        if(args[0]=="--after-update")return 98;
        var asm=Assembly.LoadFile(args[0]);
        var gate=asm.GetType("LauncherInstance");
        using var owner=gate==null ? null : (IDisposable)gate.GetMethod("Enter",BindingFlags.NonPublic|BindingFlags.Static).Invoke(null,null);
        if(gate!=null && owner==null)return 96;
        var feed=asm.GetType("Feed");
        var answer=feed.GetMethod("Parse").Invoke(null,new object[]{File.ReadAllText("release.json")});
        var rel=answer.GetType().GetField("Launcher").GetValue(answer);
        var msg=asm.GetType("SelfUpdate").GetMethod("Run").Invoke(null,new object[]{rel,Activator.CreateInstance(asm.GetType("Job"))});
        File.WriteAllText(Environment.GetEnvironmentVariable("KOMP_FIXTURE_REPLY") ?? "reply.txt",msg==null?"ready":msg.ToString());
        return 0;
    }
}
