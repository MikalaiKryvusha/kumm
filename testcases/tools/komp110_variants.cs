// Plan 151. Exercise the shipping transaction and Stronghold controls. No installed copy.
using System;
using System.IO;
using System.Linq;
using System.Reflection;
using System.Collections.Generic;
using System.Windows.Forms;

static class VariantChecks
{
    static void Check(bool ok,string message) { if(!ok) throw new Exception(message); }
    static string Put(string root,string path,string text)
    {
        string file=Path.Combine(root,path);
        Directory.CreateDirectory(Path.GetDirectoryName(file));
        File.WriteAllText(file,text);
        return Komp.Hash(file);
    }
    static void Press(Control element) =>
        element.GetType().GetMethod("Activate",BindingFlags.NonPublic|BindingFlags.Instance).Invoke(element,null);

    [STAThread] public static void Main(string[] args)
    {
        string work=args[0],root=Path.Combine(work,"game"),pack=Path.Combine(work,"bundle");
        Check(File.Exists(Path.Combine(work,"fixture-only")) && KrinikOblivionLauncher.Dry,"fixture");
        var sha=Put(root,Komp.Shipping,"game");
        Put(root,Komp.Bootstrap,"game");
        Directory.CreateDirectory(Path.Combine(root,Komp.Data));
        string archive=Komp.Data+"/voices.bsa";
        string original=Put(root,archive,"original");
        var artifacts=new Dictionary<string,object>();
        foreach(string name in new[]{"full","fixed","ru","en","voice"})
        {
            string target=name=="voice"?archive:Komp.Data+"/"+name+".txt";
            artifacts[name]=new {path=target,source="payload/"+name,size=name.Length,
                sha256=Put(pack,"payload/"+name,name),original=name=="voice"?original:null};
        }
        var rows=(from id in new[]{"full","fixed"} from language in new[]{"ru","en"}
                  from voice in new[]{"SynthVoiceRu","original"}
                  select new {id,language,voice,launch=Komp.Bootstrap,
                    artifacts=voice=="original"?new[]{id,language}:new[]{id,language,"voice"}}).ToArray();
        var primary=rows.Where(x=>(x.language=="ru")==(x.voice=="SynthVoiceRu")).ToArray();
        var alt=rows.Except(primary).ToArray();
        void Write(object[] variants)
        {
            Put(pack,"catalog.json",KompJson.Write(new {release="0.4.1",executableSha256=sha,artifacts,
                                                         profiles=primary,voiceVariants=variants}));
        }
        Write(alt);
        var planner=KompPlanner.Load(pack);
        void Apply(int i)
        {
            var r=rows[i];
            var state=planner.Inspect(root);
            var plan=planner.PlanVoice(state,"install",r.id,r.language,r.voice);
            Check(plan.Applicable,"conflict");
            new KompInstall(planner).Apply(state,"install",plan);
            var saved=KompPlanner.ReadJournal(root);
            Check(saved.Profile==r.id && saved.Language==r.language && saved.Voice==r.voice,"receipt");
            Check(File.ReadAllText(Path.Combine(root,archive))==(r.voice=="original"?"original":"voice"),"sound");
            Check(KompPlanner.Load(pack).Inspect(root).Status=="installed","reopen");
        }
        for(int i=0;i<8;i++)
            for(int j=0;j<8;j++) {Apply(i);Apply(j);}
        Console.WriteLine("PASS 64 transitions including repeats");
        var final=planner.Inspect(root);
        new KompInstall(planner).Apply(final,"remove",planner.Plan(final,"remove","clean",null));
        Check(Komp.Hash(Path.Combine(root,archive))==original,"restore");
        var bad=alt.Cast<object>().ToArray();
        bad[1]=bad[0];Write(bad);
        try {KompPlanner.Load(pack);throw new Exception("accepted duplicate");}
        catch(InvalidDataException) {}
        Write(alt);
        Console.WriteLine("PASS removal and duplicate refusal");

        var candidate=KompPlanner.Load(args[1]);
        Check(candidate.Profiles.Length==8,"real candidate");
        var choices=candidate.Profiles.Select(p=>(p.Id,p.Language)).ToList();
        Games.Choose(root);
        Application.EnableVisualStyles();
        Ui.Init();
        var launcher=new Launcher();
        using(var form=launcher.Form)
        {
            form.ShowInTaskbar=false;form.Opacity=0;form.Show();
            var dialog=(SetupDialog)typeof(Launcher).GetField("setup",BindingFlags.NonPublic|BindingFlags.Instance).GetValue(launcher);
            foreach(var language in new[]{Ui.Lang.Ru,Ui.Lang.En})
            foreach(bool install in new[]{true,false})
            {
                Ui.Set(language);
                dialog.OpenForm(install,form.Picture(dialog),form.Zoom,root,"full","ru",choices,"SynthVoiceRu");
                var fields=dialog.Controls.OfType<PaperSelect>().OrderBy(c=>c.Left).ToArray();
                Check(fields.Length==2 && fields.All(c=>c.Visible) && fields[0].Right<fields[1].Left,"fields");
                Press(fields[1]);
                var menu=form.Controls.OfType<PaperList>().Single(x=>x.Visible);
                Check(menu.Left==fields[1].Left+dialog.Left,"popup anchor");
                Press(menu.Controls.OfType<PaperItem>().Single(x=>x.Code=="en"));
                Check(dialog.Voice=="original" && dialog.Language=="ru","voice only");
                form.SaveSnapshot(Path.Combine(args[2],"voice-"+language+"-"+install+".png"));
                Press(fields[0]);
                Press(menu.Controls.OfType<PaperItem>().Single(x=>x.Code=="en"));
                Check(dialog.Language=="en" && dialog.Voice=="original","text only");
                dialog.Close();
            }
            dialog.OpenForm(true,form.Picture(dialog),form.Zoom,root,"full","ru",choices.Take(4).ToList());
            Check(dialog.Controls.OfType<PaperSelect>().Count(c=>c.Visible)==1,"old selector");
            dialog.Close();
        }
        Console.WriteLine("PASS 8 real variants, both Windows forms and languages, old selector");
    }
}
