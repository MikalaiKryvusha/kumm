// Snow, petals and leaves of the launcher window, cases of KUMM ideas/oblivion/38_launcher_snow.md and 39_launcher_seasons.md. Built and started by komp054_snow.py together with the sources
// of the launcher, so the real window and the real class run here. Modes: check, on a desktop of its own that nobody sees · cost, a window
// behind every other one, for the season of SNOW_DAY · film <folder>, raw frames for the eye · sheet <folder>, every shape, large and in its sizes.
using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.Drawing;
using System.Drawing.Imaging;
using System.IO;
using System.Linq;
using System.Reflection;
using System.Runtime.InteropServices;
using System.Threading;
using System.Windows.Forms;

static class SnowStand
{
    const BindingFlags Hidden = BindingFlags.Instance | BindingFlags.NonPublic | BindingFlags.Public;
    [DllImport("user32.dll", CharSet = CharSet.Unicode, SetLastError = true)] static extern IntPtr CreateDesktop(string name, IntPtr device, IntPtr mode, uint flags, uint access, IntPtr attributes);
    [DllImport("user32.dll", SetLastError = true)] static extern bool SetThreadDesktop(IntPtr desktop);
    [DllImport("user32.dll")] static extern bool SetProcessDpiAwarenessContext(IntPtr value);
    [DllImport("user32.dll")] static extern bool SetWindowPos(IntPtr window, IntPtr after, int x, int y, int cx, int cy, uint flags);
    [DllImport("user32.dll")] static extern IntPtr WindowFromPoint(Point p);
    [DllImport("user32.dll")] static extern IntPtr GetAncestor(IntPtr window, uint kind);
    [DllImport("user32.dll", CharSet = CharSet.Unicode)] static extern int GetClassName(IntPtr window, System.Text.StringBuilder name, int max);

    [DllImport("kernel32.dll")] static extern IntPtr GetCurrentThread();
    [DllImport("user32.dll")] static extern bool GetUpdateRect(IntPtr window, IntPtr r, bool erase);
    [DllImport("dwmapi.dll")] static extern int DwmGetWindowAttribute(IntPtr window, int what, out int value, int size);
    [DllImport("kernel32.dll")] static extern bool GetThreadTimes(IntPtr thread, out long born, out long gone, out long inside, out long own);

    static T Get<T>(object from, string name) => (T)from.GetType().GetField(name, Hidden).GetValue(from);
    static object Call(object on, string name, params object[] args) => on.GetType().GetMethod(name, Hidden).Invoke(on, args);
    static void Need(bool right, string what) { if (!right) throw new Exception(what); }
    static void Day(string day, int seed = 7, string more = "") => Environment.SetEnvironmentVariable("KRINIK_LAUNCHER_SNOW", day + ";" + seed + more);

    // The window lives by its own timer for a while.
    static void Live(double seconds)
    {
        for (var until = DateTime.UtcNow.AddSeconds(seconds); DateTime.UtcNow < until;) { Application.DoEvents(); Thread.Sleep(2); }
    }

    // What really stands in the window against the picture of the snow, outside of its buttons and panels. A trail or a missing flake shows here.
    static int Wrong(MetalWindow w, Snow snow)
    {
        var size = w.ClientSize;
        using (var shot = new Bitmap(size.Width, size.Height, PixelFormat.Format32bppArgb))
        {
            using (var g = Graphics.FromImage(shot))
            using (var from = Graphics.FromHwnd(w.Handle))
            {
                IntPtr a = g.GetHdc(), b = from.GetHdc();
                BitBlt(a, 0, 0, size.Width, size.Height, b, 0, 0, 0x00CC0020);
                from.ReleaseHdc(b);
                g.ReleaseHdc(a);
            }
            int[] seen = Pixels(shot), want = new int[seen.Length];
            Marshal.Copy(Get<IntPtr>(snow, "bits"), want, 0, want.Length);
            var parts = w.Controls.Cast<Control>().Where(c => c.Visible).Select(c => c.Bounds).ToArray();
            int wrong = 0;
            for (int y = 0; y < size.Height; y++)
                for (int x = 0; x < size.Width; x++)
                {
                    int i = y * size.Width + x;
                    if ((seen[i] & 0xffffff) != (want[i] & 0xffffff) && !parts.Any(p => p.Contains(x, y))) wrong++;
                }
            return wrong;
        }
    }
    [DllImport("gdi32.dll")] static extern bool BitBlt(IntPtr to, int x, int y, int w, int h, IntPtr from, int sx, int sy, uint how);

    [STAThread] static int Main(string[] args)
    {
        int code = 0;
        var thread = new Thread(() =>
        {
            try
            {
                if (args[0] != "cost")
                {
                    var desktop = CreateDesktop("KompSnow" + Guid.NewGuid().ToString("N"), IntPtr.Zero, IntPtr.Zero, 0, 0x01ff, IntPtr.Zero);
                    Need(desktop != IntPtr.Zero && SetThreadDesktop(desktop), "no private desktop");
                }
                SetProcessDpiAwarenessContext((IntPtr)(-4));
                Application.EnableVisualStyles();
                Application.SetCompatibleTextRenderingDefault(false);
                Application.ThreadException += (s, e) => { Console.WriteLine("Thread exception: " + e.Exception); Environment.Exit(3); };
                Ui.Init();
                if (args[0] == "check") Check();
                else if (args[0] == "cost") Cost();
                else if (args[0] == "sheet") Sheet(args[1]);
                else Film(args[1]);
            }
            catch (Exception ex) { Console.WriteLine("FAIL " + (ex is TargetInvocationException ? ex.InnerException : ex)); code = 1; }
        });
        thread.SetApartmentState(ApartmentState.STA);
        thread.Start();
        thread.Join();
        return code;
    }

    static MetalWindow Open()
    {
        var launcher = new Launcher();
        var handle = launcher.Form.Handle;
        SetWindowPos(handle, (IntPtr)1, 0, 0, 0, 0, 0x13);   // behind every other window, before it is shown
        launcher.Form.Show();
        SetWindowPos(handle, (IntPtr)1, 0, 0, 0, 0, 0x13);
        Application.DoEvents();
        return launcher.Form;
    }

    static int[] Pixels(Bitmap b)
    {
        var data = b.LockBits(new Rectangle(Point.Empty, b.Size), ImageLockMode.ReadOnly, PixelFormat.Format32bppPArgb);
        try { var all = new int[b.Width * b.Height]; Marshal.Copy(data.Scan0, all, 0, all.Length); return all; }
        finally { b.UnlockBits(data); }
    }

    static Snow Alone(MetalWindow window)   // a snow of the stand's own, stepped by hand
    {
        var snow = new Snow(window);
        snow.Pause(true);
        return snow;
    }
    static Array Flakes(Snow snow) => Get<Array>(snow, "flakes");
    static Rectangle[] Drawn(Snow snow) => Flakes(snow).Cast<object>().Select(f => Get<Rectangle>(f, "Drawn")).ToArray();

    static void Check()
    {
        // --- Dates
        foreach (var (day, falls) in new[] { ("2026-12-19", Falling.None), ("2026-12-20", Falling.Snow), ("2026-12-31", Falling.Snow), ("2027-01-01", Falling.Snow),
                                             ("2027-01-20", Falling.Snow), ("2027-01-21", Falling.None), ("2027-03-19", Falling.None), ("2027-03-20", Falling.Petals),
                                             ("2027-04-01", Falling.Petals), ("2027-05-20", Falling.Petals), ("2027-05-21", Falling.None), ("2026-07-20", Falling.None),
                                             ("2026-09-19", Falling.None), ("2026-09-20", Falling.Leaves), ("2026-10-31", Falling.Leaves), ("2026-11-20", Falling.Leaves),
                                             ("2026-11-21", Falling.None), ("2028-02-29", Falling.None) })
        {
            Need(Season.On(DateTime.Parse(day)) == falls, "season " + day);
            Need(Season.On(DateTime.Parse(day).AddHours(23.99)) == falls, "season late on " + day);
        }
        foreach (var (day, falls) in new[] { ("2026-12-19", Falling.None), ("2027-01-20", Falling.Snow), ("2027-01-21", Falling.None), ("2027-03-20", Falling.Petals),
                                             ("2027-05-21", Falling.None), ("2026-11-20", Falling.Leaves) })
        {
            Day(day);
            using (var w = Open())
            {
                var own = Get<Snow>(w, "snow");
                Need((own == null ? Falling.None : Get<Season>(own, "season").Kind) == falls, "window on " + day);
                w.Close();
            }
        }
        Console.WriteLine("ok   dates: snow 20.12 to 20.01, petals 20.03 to 20.05, leaves 20.09 to 20.11, nothing one day before and after, by the rule and by the window itself");
        foreach (var (day, kind) in new[] { ("2027-04-20", Falling.Petals), ("2026-10-20", Falling.Leaves) })
        {
            Day(day);
            using (var w = Open()) { Get<Snow>(w, "snow").Pause(true); Paint(w, kind); w.Close(); }
        }

        Day("2026-12-31");
        using (var w = Open())
        {
            // --- The timer: on, off while minimized, on again
            var live = Get<Snow>(w, "snow");
            var timer = Get<System.Windows.Forms.Timer>(live, "timer");
            Need(timer.Enabled, "no timer in an open window");
            w.WindowState = FormWindowState.Minimized;
            Application.DoEvents();
            Need(!timer.Enabled, "the timer runs in a minimized window");
            w.WindowState = FormWindowState.Normal;
            Application.DoEvents();
            Need(timer.Enabled, "no timer after the window came back");
            // Bug 278: the window comes back cloaked and is shown when no part of it waits to be painted
            for (int turn = 0; turn < 20; turn++)
            {
                w.WindowState = FormWindowState.Minimized;
                Application.DoEvents();
                int before = w.BackdropVersion, cloaked = -1;
                w.WindowState = FormWindowState.Normal;
                DwmGetWindowAttribute(w.Handle, 14, out cloaked, 4);
                if (turn == 0) Console.WriteLine($"     the window on its way back: cloaked {cloaked}");
                Call(w, "Reveal");
                var late = w.Controls.Cast<Control>().Where(c => c.Visible && c.IsHandleCreated && GetUpdateRect(c.Handle, IntPtr.Zero, false)).Select(c => c.Name + c.GetType().Name).ToArray();
                Need(late.Length == 0, "shown before it was painted: " + string.Join(" ", late));
                Need(w.BackdropVersion == before, "the picture of the window was drawn anew after the taskbar");
                Application.DoEvents();
            }
            Console.WriteLine("ok   twenty times to the taskbar and back: the picture is kept, nothing waits to be painted when the window is shown");
            // Bug 277: a covered window wakes with its activation, not with the slow timer
            timer.Interval = 250;
            live.GetType().GetField("seen", Hidden).SetValue(live, false);
            double stood = Get<double>(live, "time");
            Thread.Sleep(30);
            var woke = Stopwatch.StartNew();
            Call(w, "OnActivated", EventArgs.Empty);
            Need(Get<double>(live, "time") > stood && timer.Interval < 40, "the snow sleeps on in an active window");
            Console.WriteLine($"ok   activated: the next step came at once, {woke.Elapsed.TotalMilliseconds:0} ms");
            live.Pause(true);
            Console.WriteLine("ok   minimized: no timer, back: the timer runs");

            const float step = 1f / 60;
            Paint(w, Falling.Snow);

            // --- The same seed is the same snow, another seed another one
            string Track(int seed)
            {
                Day("2026-12-31", seed);
                using (var s = Alone(w))
                {
                    for (int n = 0; n < 600; n++) s.Step(step);
                    return string.Join(" ", Flakes(s).Cast<object>().Select(f => Get<float>(f, "X").ToString("R") + "," + Get<float>(f, "Y").ToString("R")));
                }
            }
            Need(Track(11) == Track(11), "the same seed gives another snow");
            Need(Track(11) != Track(12), "another seed gives the same snow");
            Console.WriteLine("ok   seed: repeats to the last digit, another seed is another snow");

            // --- Wind and density over ten minutes, without drawing
            Day("2026-12-31", 5);
            using (var s = Alone(w))
            {
                s.Step(0f);
                var all = Flakes(s).Cast<object>().ToArray();
                float thin = 9, thick = 0, east = 0, west = 0, jerk = 0, apart = 0;
                int turns = 0, sign = 0;
                float[] was = new float[all.Length], lastX = new float[all.Length], lastY = new float[all.Length];
                for (int n = 0; n < 36000; n++)
                {
                    var x0 = all.Select(f => Get<float>(f, "X")).ToArray();
                    var y0 = all.Select(f => Get<float>(f, "Y")).ToArray();
                    if (n % 6 != 0) { Call(s, "Move", step); continue; }
                    Call(s, "Move", step);
                    float density = (float)Call(s, "Density", Get<double>(s, "time"));
                    thin = Math.Min(thin, density); thick = Math.Max(thick, density);
                    float sum = 0, left = 0, right = 0; int count = 0, ln = 0, rn = 0;
                    for (int i = 0; i < all.Length; i++)
                    {
                        float x = Get<float>(all[i], "X"), y = Get<float>(all[i], "Y"), v = (x - x0[i]) / step;
                        // Since the last look it may have come in anew at the top or round the side: then it is another flake.
                        bool same = n > 0 && y > lastY[i] && Math.Abs(x - lastX[i]) < 30;
                        lastX[i] = x; lastY[i] = y;
                        if (Math.Abs(v) > 300 || y < y0[i]) { was[i] = float.NaN; continue; }
                        if (same && !float.IsNaN(was[i])) jerk = Math.Max(jerk, Math.Abs(v - was[i]));
                        was[i] = v;
                        sum += v; count++;
                        if (x < 320) { left += v; ln++; } else if (x > 640) { right += v; rn++; }
                    }
                    float mean = sum / Math.Max(1, count);
                    east = Math.Max(east, mean); west = Math.Min(west, mean);
                    if (ln > 5 && rn > 5) apart = Math.Max(apart, Math.Abs(left / ln - right / rn));
                    if (Math.Abs(mean) > 4 && Math.Sign(mean) != sign) { sign = Math.Sign(mean); turns++; }
                }
                int thickSteps = 0, galeSteps = 0, both = 0;
                for (double t = 0; t < 7200; t += .5)
                {
                    bool a = (float)Call(s, "Snowstorm", t) > .5f, b = (float)Call(s, "Gale", t) > .5f;
                    if (a) thickSteps++; if (b) galeSteps++; if (a && b) both++;
                }
                Console.WriteLine($"     two hours: thick snow {thickSteps / 144.0:0} % of the time, strong wind {galeSteps / 144.0:0} %, both {both / 144.0:0} %");
                Console.WriteLine($"     ten minutes: density {thin:0.00} to {thick:0.00}, wind {west:0} to {east:0} px/s, it turns {turns} times, left and right side up to {apart:0} px/s apart, largest change in a tenth of a second {jerk:0.0} px/s");
                Need(thick - thin > .3f, "the density hardly changes");
                Need(east > 8 && west < -8 && turns >= 6, "the wind does not turn");
                Need(apart > 8, "the gusts are the same everywhere");
                Need(jerk < 12, "the snow trembles");
            }
            Console.WriteLine("ok   wind and density change by chance and softly");
            w.Close();
        }
        // --- Windows without animations: the flakes are there and stand still
        Day("2026-12-31", 7, ";still");
        using (var w = Open())
        {
            var live = Get<Snow>(w, "snow");
            string Place() => string.Join(" ", Drawn(live).Select(r => r.ToString()));
            Live(1.2);
            string one = Place();
            int there = Drawn(live).Count(r => !r.IsEmpty);
            Live(1.5);
            bool looked = Get<bool>(live, "seen");
            Need(!looked || there > 40 && one == Place(), $"without animations {there} flakes, still: {one == Place()}");
            Console.WriteLine(looked ? $"ok   without animations: {there} flakes stand still" : "SKIPPED without animations: nobody sees a window on this desktop");
            w.Close();
        }
        Console.WriteLine("     animations of this Windows are " + ((bool)typeof(Snow).GetMethod("Animated", BindingFlags.Static | BindingFlags.NonPublic).Invoke(null, null) ? "on" : "off"));
        Console.WriteLine("PASS");
    }

    static void Paint(MetalWindow w, Falling kind)
    {
        // --- The picture: nothing but the flakes changes, never a pixel under a letter, and it all comes back
        var snow = Alone(w);
        const float step = 1f / 60;
        snow.Step(step);
        var ground = Pixels(w.SnowGround().picture);
        var frame = new int[ground.Length];
        void Look() => Marshal.Copy(Get<IntPtr>(snow, "bits"), frame, 0, frame.Length);
        Look();
        int width = w.SnowGround().picture.Width, closed = 0, behind = 0, visits = 0, most = 0, least = 999;
        var closedAt = new bool[frame.Length];
        for (int i = 0; i < frame.Length; i++) if ((uint)frame[i] >> 24 == 0) { closedAt[i] = true; closed++; }
        Need(closed > 1000, "nothing of the logo and the letters is closed: " + closed);
        var fronts = w.SnowGround().covered.Select(c => c.at).ToArray();
        var free = new bool[frame.Length];
        for (int n = 1; n <= 2400; n++)
        {
            snow.Step(step);
            if (n % 60 != 0) continue;
            Look();
            var rects = Drawn(snow).Where(r => !r.IsEmpty).ToArray();
            most = Math.Max(most, rects.Length);
            least = Math.Min(least, rects.Length);
            Array.Clear(free, 0, free.Length);
            foreach (var r in rects)
            {
                if (fronts.Any(f => f.IntersectsWith(r))) visits++;
                for (int y = r.Top; y < r.Bottom; y++) for (int x = r.Left; x < r.Right; x++) free[y * width + x] = true;
            }
            for (int i = 0; i < frame.Length; i++)
            {
                bool changed = (frame[i] & 0xffffff) != (ground[i] & 0xffffff);
                if (!changed) continue;
                Need(free[i], $"step {n}: a pixel outside of every flake has changed, {i % width},{i / width}");
                Need(!closedAt[i], $"step {n}: a flake lies on a letter, {i % width},{i / width}");
                if ((uint)frame[i] >> 24 < 255) behind++;
            }
        }
        Need(visits > 20 && behind > 0, $"no flake came near the logo: {visits}, {behind}");
        var flakes = Flakes(snow);
        for (int i = flakes.Length - 1; i >= 0; i--) Call(snow, "TakeOut", flakes.GetValue(i));
        Look();
        for (int i = 0; i < frame.Length; i++) Need((frame[i] & 0xffffff) == (ground[i] & 0xffffff), "the picture does not come back at " + i);
        Console.WriteLine($"ok   {kind} {width}x{frame.Length / width}: 2400 steps, {least} to {most} flakes, {visits} times beside the logo, no pixel of {closed} under it touched, the picture comes back whole");
    }

    // The price of a step in a window that really is on the screen. It stands behind a window that covers the monitor, or not at all.
    static void Cost()
    {
        var screen = Screen.PrimaryScreen.WorkingArea;
        // Every point of the screen where the launcher is going to stand has to belong to some program, never to the desktop.
        for (int i = 0; i < 40; i++)
        {
            var p = new Point(screen.Left + (2 * (i % 8) + 1) * screen.Width / 16, screen.Top + (2 * (i / 8) + 1) * screen.Height / 10);
            var name = new System.Text.StringBuilder(64);
            GetClassName(GetAncestor(WindowFromPoint(p), 2), name, name.Capacity);
            if (name.Length > 0 && name.ToString() != "Progman" && name.ToString() != "WorkerW") continue;
            Console.WriteLine($"SKIPPED the desktop can be seen at {p}, so could the launcher");
            return;
        }
        Day(Environment.GetEnvironmentVariable("SNOW_DAY") ?? "2026-12-31");
        using (var w = Open())
        {
            var live = Get<Snow>(w, "snow");
            live.Pause(true);
            bool seen = (bool)Call(live, "Seen");
            var snow = Alone(w);
            var build = Stopwatch.StartNew();
            snow.Step(0f);
            double first = build.Elapsed.TotalMilliseconds;
            for (int n = 0; n < 200; n++) snow.Step(1f / 60);   // compiled and warm
            var times = new List<double>();
            long Used() { GetThreadTimes(GetCurrentThread(), out _, out _, out long inside, out long own); return inside + own; }
            var watch = new Stopwatch();
            int gc = GC.CollectionCount(0);
            for (int n = 0; n < 1500; n++)
            {
                watch.Restart();
                snow.Step(1f / 60);
                times.Add(watch.Elapsed.TotalMilliseconds);
                Thread.Sleep(1);
            }
            int trail = Wrong(w, snow), changed = 0;
            w.Refresh();   // its own WM_PAINT over the whole window
            var own = Get<Snow>(w, "snow");
            Need(trail == 0, $"{trail} pixels of the window are not those of the snow after 1700 steps");
            Console.WriteLine("ok   no trail: after 1700 steps every pixel of the window is the one of the picture");
            // The snow of the window itself: it goes to sleep while covered, so it is told here that somebody sees it
            own.Pause(false);
            own.GetType().GetField("nextLook", Hidden).SetValue(own, double.MaxValue);
            own.GetType().GetField("seen", Hidden).SetValue(own, true);
            own.GetType().GetField("moving", Hidden).SetValue(own, true);
            Get<System.Windows.Forms.Timer>(own, "timer").Interval = 15;
            double before = Get<double>(own, "time");
            Live(3);
            double went = Get<double>(own, "time") - before;
            own.Pause(true);
            Need(went > 2.5 && went < 3.5, $"three seconds were {went:0.0} s of snow");
            changed = Wrong(w, own);
            Need(changed == 0, $"{changed} pixels of the window are not those of its own snow");
            w.Refresh();
            Need((changed = Wrong(w, own)) == 0, $"after a WM_PAINT {changed} pixels are not those of the snow");
            Console.WriteLine($"ok   by its own timer: three seconds gave {went:0.0} s of snow, no trail, a WM_PAINT keeps the flakes");
            // Another program that loads the processor makes every step longer, up to twice. Short series, and the calm quarter of them counts.
            (double calm, double middle) Series()
            {
                var all = new List<double>();
                for (int s = 0; s < 16; s++)
                {
                    long from = Used();
                    for (int n = 0; n < 80; n++) snow.Step(1f / 60);
                    all.Add((Used() - from) / 10000.0 / 80);
                    Thread.Sleep(30);
                }
                all.Sort();
                return (all.Take(4).Average(), all[8]);
            }
            var (each, eachMiddle) = Series();
            // The peak of a storm: every one of the flakes is there
            var ranks = Flakes(snow).Cast<object>().ToArray();
            foreach (var f in ranks) f.GetType().GetField("Rank", Hidden).SetValue(f, -9f);
            for (int n = 0; n < 50; n++) snow.Step(1f / 60);
            var peak = new List<double>();
            var (top, topMiddle) = Series();
            for (int n = 0; n < 1200; n++) { watch.Restart(); snow.Step(1f / 60); peak.Add(watch.Elapsed.TotalMilliseconds); if (n % 4 == 0) Thread.Sleep(1); }
            peak.Sort();
            Console.WriteLine($"peak, {Drawn(snow).Count(r => !r.IsEmpty)} flakes: {top:0.00} ms of the processor in the calm series, {topMiddle:0.00} in the middle one, by the clock median {peak[600]:0.00}, 99 % {peak[1188]:0.00}");
            // Where the time goes: the flakes in memory, then the copies to the window
            double show = 0;
            for (int n = 0; n < 300; n++)
            {
                snow.Step(1f / 60);
                watch.Restart();
                Call(snow, "Show");
                show += watch.Elapsed.TotalMilliseconds;
                Thread.Sleep(1);
            }
            Console.WriteLine($"copies to the window: {show / 300:0.00} ms of a step");
            times.Sort();
            Console.WriteLine($"window {w.ClientSize.Width}x{w.ClientSize.Height} at {w.Zoom:0.00}, behind another one: seen {seen}");
            Console.WriteLine($"step: {each:0.00} ms of the processor in the calm series, {eachMiddle:0.00} in the middle one");
            Console.WriteLine($"by the clock, other programs included: mean {times.Average():0.00} ms, 99 % under {times[(int)(times.Count * .99)]:0.00}, worst {times.Last():0.00} · first picture {first:0} ms · garbage collections {GC.CollectionCount(0) - gc}");
            Need(each < 4 && top < 4, "a step costs too much");
            Need(!seen, "the window is covered and the snow does not see it");
            w.Close();
        }
        Console.WriteLine("PASS");
    }

    // Every shape as it is drawn at 100, 200 and 300 % and once large, on the dark, the middle and the light of the wallpaper.
    static void Sheet(string folder)
    {
        using (var sheet = new Bitmap(1500, 1240, PixelFormat.Format32bppRgb))
        {
            using (var g = Graphics.FromImage(sheet))
            {
                g.Clear(Color.FromArgb(58, 66, 58));
                g.FillRectangle(new SolidBrush(Color.FromArgb(150, 160, 165)), 0, 620, 1500, 620);
                int y = 10;
                foreach (var back in new[] { 0, 620 })
                {
                    y = back + 10;
                    foreach (var season in new[] { Season.Leaves, Season.Petals })
                    {
                        int x = 10;
                        for (int look = 0; look < season.Looks; look++)
                        {
                            Put(g, Shape.Draw(season.Kind, look, 72), x, y);
                            int at = x;
                            foreach (var d in season.Depths) { var s = Shape.Draw(season.Kind, look, (d.R0 + d.R1) / 2 * 2); Put(g, s, at, y + 155); at += s.Side + 6; }
                            at = x;
                            foreach (var d in season.Depths) { var s = Shape.Draw(season.Kind, look, (d.R0 + d.R1) / 2); Put(g, s, at, y + 220); at += s.Side + 6; }
                            x += 164;
                        }
                        y += 300;
                    }
                }
            }
            sheet.Save(Path.Combine(folder, "still.png"));
        }
        Console.WriteLine("sheet");
    }

    static void Put(Graphics g, Shape s, int x, int y)
    {
        using (var b = new Bitmap(s.Side, s.Side, PixelFormat.Format32bppPArgb))
        {
            var data = b.LockBits(new Rectangle(0, 0, s.Side, s.Side), ImageLockMode.WriteOnly, PixelFormat.Format32bppPArgb);
            for (int row = 0; row < s.Side; row++) Marshal.Copy(s.Pixels.Skip(row * s.Side).Take(s.Side).Select(p => (int)p).ToArray(), 0, data.Scan0 + row * data.Stride, s.Side);
            b.UnlockBits(data);
            g.DrawImageUnscaled(b, x, y);
        }
    }

    // Frames of the whole window as the player sees it, 30 a second, for ffmpeg.
    static void Film(string folder)
    {
        Day(Environment.GetEnvironmentVariable("SNOW_DAY") ?? "2026-12-31", int.Parse(Environment.GetEnvironmentVariable("SNOW_SEED") ?? "7"), Environment.GetEnvironmentVariable("SNOW_MORE") ?? "");
        using (var w = Open())
        {
            Get<Snow>(w, "snow").Pause(true);
            for (int i = 0; i < 40; i++) { Application.DoEvents(); Thread.Sleep(25); }
            var snow = Alone(w);
            int seconds = int.Parse(Environment.GetEnvironmentVariable("SNOW_SECONDS") ?? "10");
            using (var whole = w.Picture(null))
            using (var small = new Bitmap(whole.Width / 2 / 2 * 2, whole.Height / 2 / 2 * 2, PixelFormat.Format32bppRgb))
            using (var shot = new Bitmap(whole.Width, whole.Height, PixelFormat.Format32bppRgb))
            using (var sink = File.Create(Path.Combine(folder, "raw.bgra")))
            {
                var parts = w.Controls.Cast<Control>().Where(c => c.Visible).Select(c => c.Bounds).ToArray();
                for (int n = 0; n < seconds * 30; n++)
                {
                    snow.Step(1f / 60);
                    snow.Step(1f / 60);
                    using (var g = Graphics.FromImage(shot))
                    {
                        g.DrawImageUnscaled(snow.Picture, 0, 0);
                        foreach (var p in parts) g.DrawImage(whole, p, p, GraphicsUnit.Pixel);
                    }
                    if (n == 60) shot.Save(Path.Combine(folder, "still.png"));
                    using (var g = Graphics.FromImage(small))
                    {
                        g.InterpolationMode = System.Drawing.Drawing2D.InterpolationMode.Bilinear;
                        g.DrawImage(shot, new Rectangle(Point.Empty, small.Size));
                    }
                    var pixels = Pixels(small);
                    var bytes = new byte[pixels.Length * 4];
                    Buffer.BlockCopy(pixels, 0, bytes, 0, bytes.Length);
                    sink.Write(bytes, 0, bytes.Length);
                }
                Console.WriteLine($"{small.Width}x{small.Height}");
            }
            w.Close();
        }
    }
}
