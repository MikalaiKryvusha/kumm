// Compile with the production sources. Exercise the pure client path without a WinForms message loop.
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using System.Web.Script.Serialization;

class Model042
{
    static void Check(bool ok,string field) { if (!ok) throw new Exception(field); }
    static int Main(string[] args)
    {
        try
        {
            var answer = args[0]=="--network" ? Feed.Read() : Feed.Parse(File.ReadAllText(args[0]));
            var target = answer.BuildFor(args[1]);
            var mode = Delivery.Decide(answer,args[2],target,args[3]);
            if (target?.HasInventory==true && answer.Launcher!=null && !Feed.Newer(answer.Launcher.Number,args[2]) &&
                Feed.Newer(target.Number,args[3]) && Delivery.Available(target)) {
                Check(mode==Delivery.Action.Unavailable,"unverified pack offered");
                try {
                    byte[] bytes=args[0]=="--network"?null:File.ReadAllBytes("inventory.json");
                    target.CheckedInventory=Feed.CheckInventory(target,bytes);
                    Feed.CheckInventory(target,target.CheckedInventory);
                } catch(Exception e) when(e is InvalidDataException || e is Delta.UnsupportedOperations) { target.RejectedInventory=true; }
                mode=Delivery.Decide(answer,args[2],target,args[3]);
            }
            Console.WriteLine(mode);
            Check(mode.ToString()==args[4],"decision");
            if(args.Length<6) return 0;
            var m = Delta.Parse(File.ReadAllText(args[5]));
            var resolved = Delivery.Resolve(target,m);
            var planner=KompPlanner.Load(args[6]);
            m.CheckRecipe(planner);
            foreach(string edition in new[]{"fixed","full"})
            foreach(string lang in new[]{"en","ru"})
            foreach(string voice in new[]{"original","SynthVoiceRu"})
            {
                var files=planner.Payload(edition,lang,voice).ToArray();
                var selected=Delta.Select(m,files);
                var plan=new Delta.Plan{M=selected};
                foreach(var e in selected.Files)plan.AddTransfer(e);
                Check(Delta.UnfitAsset(plan,resolved)==null,"unavailable unit");
                long bytes=0;
                foreach(var u in plan.Units.Values)
                {
                    var a=resolved.Assets.Single(x=>x.Name==u.Asset);
                    if(a.Url.Contains("/base/"))bytes+=a.Size;
                }
                Console.WriteLine($"{edition}/{lang}/{voice} {plan.Bytes} {bytes}");
            }
            return 0;
        }
        catch(Exception ex){Console.Error.WriteLine(ex);return 1;}
    }
}
