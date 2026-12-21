// Test native paste only on an isolated window station with its own clipboard.
using System;
using System.IO;
using System.Linq;
using System.Reflection;
using System.Drawing;
using System.Windows.Forms;
using System.Runtime.InteropServices;
using System.Diagnostics;
using System.Threading;
class DisplayCheck {
    [DllImport("user32.dll",SetLastError=true,CharSet=CharSet.Unicode)]
    static extern IntPtr CreateWindowStation(string name,uint flags,uint access,IntPtr attr);
    [DllImport("user32.dll",SetLastError=true)] static extern bool SetProcessWindowStation(IntPtr station);
    [DllImport("user32.dll")] static extern IntPtr GetProcessWindowStation();
    [DllImport("user32.dll",SetLastError=true,CharSet=CharSet.Unicode)]
    static extern IntPtr CreateDesktop(string name,IntPtr device,IntPtr mode,uint flags,uint access,IntPtr attr);
    [DllImport("user32.dll",SetLastError=true)] static extern bool SetThreadDesktop(IntPtr desktop);
    [DllImport("user32.dll")] static extern IntPtr SendMessage(IntPtr h,int m,IntPtr wp,ref Rectangle bounds);
    [DllImport("user32.dll")] static extern bool OpenClipboard(IntPtr owner);
    [DllImport("user32.dll")] static extern bool EmptyClipboard();
    [DllImport("user32.dll")] static extern bool CloseClipboard();
    [DllImport("user32.dll")] static extern IntPtr SetClipboardData(uint format,IntPtr memory);
    [DllImport("kernel32.dll")] static extern IntPtr GlobalAlloc(uint flags,UIntPtr size);
    [DllImport("kernel32.dll")] static extern IntPtr GlobalLock(IntPtr h);
    [DllImport("kernel32.dll")] static extern bool GlobalUnlock(IntPtr h);
    static void Put(IntPtr owner,string text){
        Require(privateStation!=IntPtr.Zero && GetProcessWindowStation()==privateStation,"not private");
        Require(OpenClipboard(owner),"open clipboard");
        try {
            Require(EmptyClipboard(),"clear isolated clipboard");
            byte[] bytes=System.Text.Encoding.Unicode.GetBytes(text+"\0");
            var memory=GlobalAlloc(2,(UIntPtr)bytes.Length);
            var addr=GlobalLock(memory);
            Require(addr!=IntPtr.Zero,"memory");
            Marshal.Copy(bytes,0,addr,bytes.Length);
            GlobalUnlock(memory);
            Require(SetClipboardData(13,memory)!=IntPtr.Zero,"write text");
        } finally { CloseClipboard(); }
    }
    static IntPtr privateStation;
    const BindingFlags Flags=BindingFlags.NonPublic|BindingFlags.Public|BindingFlags.Instance;
    static object Field(object x,string name)=>x.GetType().GetField(name,Flags).GetValue(x);
    static void Require(bool ok,string msg){if(!ok)throw new Exception(msg);}
    [MTAThread] static int Main() {
        if(Environment.GetEnvironmentVariable("KRINIK_LAUNCHER_DRY")!="1" || !File.Exists("fixture-only"))return 2;
        var initial=GetProcessWindowStation();
        privateStation=CreateWindowStation("Komp"+Guid.NewGuid().ToString("N"),0,0x37f,IntPtr.Zero);
        if(privateStation==IntPtr.Zero || initial==privateStation || !SetProcessWindowStation(privateStation))return 3;
        bool passed=false;
        var thread=new Thread(()=>{
            try {
                var desktop=CreateDesktop("Test",IntPtr.Zero,IntPtr.Zero,0,0x1ff,IntPtr.Zero);
                Require(desktop!=IntPtr.Zero,"desktop "+Marshal.GetLastWin32Error()); Require(SetThreadDesktop(desktop),"switch "+Marshal.GetLastWin32Error()); Require(GetProcessWindowStation()==privateStation,"station");
                Run();
                passed=true;
            }catch(Exception e){Console.WriteLine(e);}
        });
        thread.SetApartmentState(ApartmentState.MTA);
        thread.Start();thread.Join();
        return passed?0:1;
    }
    static void Run(){
        string folder=Path.Combine(Environment.CurrentDirectory,new string('a',76),"Игра номер два");
        Directory.CreateDirectory(Path.Combine(folder,Komp.Data));
        Directory.CreateDirectory(Path.GetDirectoryName(Path.Combine(folder,Komp.Shipping)));
        File.WriteAllText(Path.Combine(folder,Komp.Bootstrap),"fixture");
        File.WriteAllText(Path.Combine(folder,Komp.Shipping),"fixture");
        Games.Choose(folder);
        Application.EnableVisualStyles();
        Ui.Init();
        var launcher=new Launcher();
        using var form=launcher.Form;
        form.Show();
        var sw=Stopwatch.StartNew();
        while((bool)Field(launcher,"searching") || !(bool)Field(launcher,"feedDone")){
            Application.DoEvents();Thread.Sleep(10);
            Require(sw.ElapsedMilliseconds<15000,"startup");
        }
        var dialog=(SetupDialog)Field(launcher,"setup");
        var folderField=(PaperField)Field(dialog,"folder");
        var edit=folderField.Edit;
        Require(GetProcessWindowStation()==privateStation,"private clipboard required");
        Put(form.Handle,"\""+folder+"\\\"");
        foreach(int dpi in new[]{96,120,144,192,288,384,96}){
            var bounds=new Rectangle(0,0,dpi*10,dpi*6);
            sw.Restart();
            SendMessage(form.Handle,0x02e0,(IntPtr)((dpi<<16)|dpi),ref bounds);
            var latency=sw.Elapsed.TotalMilliseconds;
            Require(Math.Abs(form.Zoom-dpi/96f)<0.001,"DPI change");
            Application.DoEvents();
            int fontChanges=0;
            EventHandler changed=(s,e)=>fontChanges++;
            var buttons=form.Controls.OfType<MetalButton>().ToArray();
            foreach(var b in buttons)b.FontChanged+=changed;
            sw.Restart();
            for(int i=0;i<20;i++)form.Relayout();
            var layout=sw.Elapsed.TotalMilliseconds;
            var refresh=typeof(Launcher).GetMethod("Refresh",Flags);
            sw.Restart();
            for(int i=0;i<20;i++)refresh.Invoke(launcher,null);
            var refreshTime=sw.Elapsed.TotalMilliseconds;
            foreach(var b in buttons)b.FontChanged-=changed;
            Require(fontChanges==0,"unnecessary font churn");
            Console.WriteLine("dpi="+dpi+" change="+latency+" layout20="+layout+" refresh20="+refreshTime);
            foreach(var lang in new[]{Ui.Lang.Ru,Ui.Lang.En}){
                Ui.Set(lang);
                foreach(bool installing in new[]{true,false}){
                    dialog.OpenForm(installing,form.Picture(dialog),form.Zoom,folder,"full","ru",null,"original",true);
                    Application.DoEvents();
                    var primary=(MetalButton)Field(dialog,"primary");
                    var verify=(MetalButton)Field(dialog,"verify");
                    var remove=(MetalButton)Field(dialog,"remove");
                    Require(primary.Visible && primary.Enabled && verify.Visible==!installing && remove.Visible==!installing,"actions");
                    var visible=new[]{primary,verify,remove}.Where(b=>b.Visible).ToArray();
                    foreach(var b in visible){
                        Require(dialog.ClientRectangle.Contains(b.Bounds) && b.Width>0 && b.Height>0,"clipped "+b.Text);
                        Require(visible.All(x=>x==b||!b.Bounds.IntersectsWith(x.Bounds)),"overlap "+b.Text);
                        Require(dialog.GetChildAtPoint(new Point(b.Left+b.Width/2,b.Top+b.Height/2))==b,"hit target");
                    }
                    edit.Focus();edit.SelectAll();edit.Paste();
                    Require(edit.Text=="\""+folder+"\\\"" && SetupDialog.NormalizeFolder(edit.Text)==folder,"paste focus="+edit.Focused+" expected="+folder+" got="+edit.Text);
                    Require(SetupDialog.NormalizeFolder(edit.Text+"missing")==null,"invalid path");
                    dialog.Cancel();Application.DoEvents();
                }
            }
        }
        Console.WriteLine("PASS RU/EN native paste, path, settings and install actions, DPI change and return");
    }
}
