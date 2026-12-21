// Run the actual launcher assembly without starting the game. Only disposable fixtures are writable.
using System;
using System.IO;
using System.Reflection;
class Test247 {
    const BindingFlags All = BindingFlags.Public|BindingFlags.NonPublic|BindingFlags.Instance|BindingFlags.Static;
    static object Call(object owner,string name,params object[] args) =>
        (owner as Type ?? owner.GetType()).GetMethod(name,All).Invoke(owner is Type ? null : owner,args);
    static object Field(object obj,string name) => obj.GetType().GetField(name,All).GetValue(obj);
    static void Need(bool condition,string why) { if (!condition) throw new Exception(why); }

    [STAThread] static void Main(string[] args) {
        string root = Directory.GetCurrentDirectory();
        Need(File.Exists("fixture-only") && Environment.GetEnvironmentVariable("KRINIK_LAUNCHER_DRY")=="1","isolated only");
        var app=Assembly.LoadFile(args[0]);
        Type T(string name) => app.GetType(name,true);
        Call(T("Ui"),"Init");
        if (args[2]=="window") {
            var launcher=Activator.CreateInstance(T("Launcher"),true);
            using(var form=(System.Windows.Forms.Form)Field(launcher,"Form")) {
                form.ShowInTaskbar=false;
                form.Opacity=0;
                form.Show();
                void Wait(string screen) {
                    var limit=DateTime.UtcNow.AddSeconds(15);
                    do {
                        System.Windows.Forms.Application.DoEvents();
                        System.Threading.Thread.Sleep(20);
                        if ((string)Field(launcher,"screen")==screen && (bool)Field(launcher,"feedDone")) return;
                    } while(DateTime.UtcNow<limit);
                    throw new Exception(screen+" expected, got "+Field(launcher,"screen"));
                }
                Wait("steam-pending");
                var main=(System.Windows.Forms.Control)Field(launcher,"main");
                Need(main.Enabled,"retry disabled");
                Call(main,"PerformClick");
                Wait("steam-pending");
                string acf=@"steamapps\appmanifest_2623190.acf";
                File.WriteAllText(acf,File.ReadAllText(acf).Replace("\"2\"","\"4\""));
                Call(main,"PerformClick");
                Wait("found-nofiles");
                Need(main.Enabled,"install disabled");
                if (args[3]=="refresh") {
                    var copiedGame=Field(launcher,"game");
                    var dir=(string)Field(copiedGame,"Dir");
                    var choice=Activator.CreateInstance(T("SetupChoice"),All,null,new object[]{dir,"full","ru","SynthVoiceRu"},null);
                    launcher.GetType().GetField("chosen",All).SetValue(launcher,choice);
                    var oldHash=(string)Field(copiedGame,"Fingerprint");
                    File.AppendAllText(Path.Combine(dir,@"OblivionRemastered\Binaries\Win64\OblivionRemastered-Win64-Shipping.exe"),"test change");
                    Call(launcher,"ReadFeedAsync");
                    double gap=0;
                    var total=System.Diagnostics.Stopwatch.StartNew();
                    while (!(bool)Field(launcher,"feedDone") && total.Elapsed.TotalSeconds<10) {
                        var tick=System.Diagnostics.Stopwatch.StartNew();
                        System.Windows.Forms.Application.DoEvents();
                        gap=Math.Max(gap,tick.Elapsed.TotalMilliseconds);
                        System.Threading.Thread.Sleep(2);
                    }
                    var rel=Call(launcher,"BuildRelease");
                    Console.WriteLine("reload "+Field(rel,"Tag")+" maximum UI dispatch ms "+gap+" old choice="+(Field(launcher,"chosen")!=null));
                    Need(oldHash!=(string)Field(Field(launcher,"game"),"Fingerprint"),"stale executable");
                    Need((string)Field(rel,"Tag")=="v0.4.2" && Field(launcher,"chosen")==null,"retained choice on changed release");
                }
                Call(main,"PerformClick");
                System.Windows.Forms.Application.DoEvents();
                Need(((System.Windows.Forms.Control)Field(launcher,"setup")).Visible,"install did not open setup");
                Console.WriteLine("PASS pending, retry while busy, retry after Steam finished, install opens setup");
            }
            return;
        }
        var p=Call(T("KompPlanner"),"Load",args[1]);
        var release=Activator.CreateInstance(T("Feed+Release"),true);
        void Set(string key,string value)=>release.GetType().GetField(key,All).SetValue(release,value);
        Set("GameFingerprint",args[3]);
        Set("GameVersion","1.512.105.0");
        Need((bool)Call(p,"MatchesRelease",release),"valid marker refused");
        Set("GameVersion","1.513.105.0");
        Need(!(bool)Call(p,"MatchesRelease",release),"wrong version accepted");
        Set("GameVersion","1.512.105.0");
        Set("GameFingerprint",new string('a',64));
        Need(!(bool)Call(p,"MatchesRelease",release),"wrong fingerprint accepted");
        var tx=Activator.CreateInstance(T("KompInstall"),All,null,new object[]{p},null);
        object Read() => Call(p,"Inspect",root,false,false);
        string State() => (string)Field(Read(),"Status");
        string action=args[2];
        if (action=="invalid" || action=="unsupported") { Need(State()==action,State()); return; }
        var g=Read();
        Need(State()=="ready",State());
        var plan=Call(p,"Plan",g,"install","fixed","en");
        Need((bool)Field(plan,"Applicable"),"conflict");
        bool changed=false;
        Action<int,int> progress=(d,t)=>{
            if(changed || action=="install")return;
            if(File.Exists(".komp/transaction/undo.json") != (action=="commit"))return;
            File.AppendAllText(@"OblivionRemastered\Binaries\Win64\OblivionRemastered-Win64-Shipping.exe","variation");
            changed=true;
        };
        try {Call(tx,"Apply",g,"install",plan,progress);}
        catch(TargetInvocationException ex) when(changed && (ex.InnerException is InvalidOperationException || ex.InnerException is InvalidDataException)) {
            Need(State()=="ready" && !File.Exists(".komp/installation.json"),"rollback failed");
            Console.WriteLine("PASS refused game change during "+action);return;
        }
        Need(!changed && action=="install","accepted change during "+action);
        var next=Read();
        Need(State()=="installed",State());
        var receipt=Field(next,"Installed");
        Need((string)Field(Field(receipt,"Launch"),"Fingerprint")==(string)Field(next,"Fingerprint"),"incorrect digest");
        Need((string)Field(receipt,"TargetGame")=="1.512.105.0","wrong pack runtime");
        var copy=Call(T("Games"),"Describe",root,null);
        Need((string)Field(copy,"BuildGame")=="1.512.105.0","wrong title");
        var job=Activator.CreateInstance(T("Job"),true);
        var audit=Call(p,"Verify",root,receipt,job,new Func<bool>(()=>false));
        Need((bool)audit.GetType().GetProperty("Clean",All).GetValue(audit),"repair reported corruption");
        Console.WriteLine("PASS installed and verified "+((Array)Field(receipt,"Files")).Length+" files "+Field(next,"Fingerprint"));
        var remove=Call(p,"Plan",next,"remove","clean","en");
        Call(tx,"Apply",next,"remove",remove,null);
        Need(State()=="ready","removal");
    }
}
