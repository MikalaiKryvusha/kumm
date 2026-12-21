// Sample the window DC without sending WM_PRINT or forcing paint during the close.
using System;
using System.IO;
using System.Collections.Generic;
using System.Drawing;
using System.Drawing.Imaging;
using System.Runtime.InteropServices;
using System.Threading;
using System.Diagnostics;
using System.Windows.Forms;

static class CloseFrames {
    [DllImport("gdi32.dll")]
    static extern bool BitBlt(IntPtr dest,int x,int y,int w,int h,IntPtr src,int a,int b,int flags);

    public static void Record(Form form, AboutDialog dialog, Action open, string folder) {
        var handle=form.Handle;
        int w=form.ClientSize.Width,h=form.ClientSize.Height;
        var frames=new List<Bitmap>();
        var timer=new Stopwatch();
        var times=new List<long>();
        using(var ready=new ManualResetEvent(false)){
            var worker=new Thread(()=>{
                using(var window=Graphics.FromHwnd(handle)){
                    var src=window.GetHdc();
                    try {
                        timer.Start();
                        ready.Set();
                        while(timer.ElapsedMilliseconds<1200){
                            long start=timer.ElapsedMilliseconds;
                            var frame=new Bitmap(w,h,PixelFormat.Format24bppRgb);
                            using(var g=Graphics.FromImage(frame)){
                                var dest=g.GetHdc();
                                bool ok=BitBlt(dest,0,0,w,h,src,0,0,0xCC0020);
                                g.ReleaseHdc(dest);
                                if(!ok)throw new IOException("Window capture failed");
                            }
                            times.Add(start);
                            frames.Add(frame);
                            while(timer.ElapsedMilliseconds-start<7)Thread.Yield();
                        }
                    } finally {window.ReleaseHdc(src);}
                }
            });
            worker.Start();
            ready.WaitOne();
            Action<int> pump=until=>{while(timer.ElapsedMilliseconds<until){Application.DoEvents();Thread.Sleep(1);}};
            pump(130);
            open();
            form.Refresh();
            pump(600);
            long startClose=timer.ElapsedMilliseconds;
            dialog.Cancel();
            long endClose=timer.ElapsedMilliseconds;
            pump(1210);
            worker.Join();
            var dir=Path.Combine(folder,"close-"+w);
            Directory.CreateDirectory(dir);
            for(int i=0;i<frames.Count;i++)using(var shot=frames[i])shot.Save(Path.Combine(dir,i+".bmp"),ImageFormat.Bmp);
            File.WriteAllText(Path.Combine(dir,"times.txt"),startClose+" "+endClose+"\n"+string.Join(" ",times));
            Console.WriteLine("Close "+w+" frames="+frames.Count+" interval="+startClose+"-"+endClose);
        }
    }
}
