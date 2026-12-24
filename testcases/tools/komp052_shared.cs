// Drives the installer of the built launcher in a disposable game folder, one process per step.
// Cases L1 to L8 of plans/launcher052_disk_space.md, called by komp052_shared.py. komp056_settings.py uses it too: KOMP_EDITION names the variant,
// KOMP_TOUCH a file that changes in the middle of the installation, KOMP_TOUCH_SAME=1 keeps its size, foresee, offer, no and clean are the look before a download and the old folders.
using System;
using System.Collections;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Reflection;

static class SharedStand
{
    const BindingFlags Flags = BindingFlags.Instance | BindingFlags.Static | BindingFlags.NonPublic | BindingFlags.Public;
    static Assembly app;
    static Type T(string name) => app.GetType(name, true);
    static object Call(object owner, string method, params object[] args) =>
        (owner as Type ?? owner.GetType()).GetMethod(method, Flags).Invoke(owner is Type ? null : owner, args);
    static object Member(object owner, string name) =>
        owner.GetType().GetField(name, Flags)?.GetValue(owner) ?? owner.GetType().GetProperty(name, Flags)?.GetValue(owner);
    static void Check(bool good, string message) { if (!good) throw new Exception(message); }

    // args: launcher, scratch root, pack folder, mode, optional path the interruption waits for
    static int Main(string[] args)
    {
        Console.SetError(new StreamWriter(Console.OpenStandardError(), new System.Text.UTF8Encoding(false)) { AutoFlush = true });
        try { return Run(args); }
        catch (TargetInvocationException e) when (e.InnerException is InvalidDataException)
        {
            Console.Error.WriteLine(e.InnerException.Message);
            return 42;
        }
    }

    static int Run(string[] args)
    {
        // The texts of the launcher, whatever the code page of the console is.
        Console.SetOut(new StreamWriter(Console.OpenStandardOutput(), new System.Text.UTF8Encoding(false)) { AutoFlush = true });
        string root = Directory.GetCurrentDirectory();
        Check(File.Exists("fixture-only") && root.StartsWith(args[1] + Path.DirectorySeparatorChar, StringComparison.OrdinalIgnoreCase) &&
              Environment.GetEnvironmentVariable("KRINIK_LAUNCHER_DRY") == "1", "stand only");
        string game = Path.Combine(root, "game"), bundle = args[2], mode = args[3];
        app = Assembly.LoadFile(args[0]);
        Call(T("Ui"), "Init");
        Func<bool> never = () => false;
        object NewJob() => Activator.CreateInstance(T("Job"), true);
        if (mode == "transport")
        {
            try
            {
                var manifest = Call(T("Delta"), "Parse", args[4]);
                Call(manifest, "CheckRecipe", Call(T("KompPlanner"), "Load", bundle));
                return 0;
            }
            catch (TargetInvocationException e) when (e.InnerException.GetType().Name == "UnsupportedOperations")
            { return 43; }
        }
        // Launch a stand-owned argument recorder only, without the downloaded pack.
        if (mode == "blocked")
        {
            Check(Call(T("Games"), "PlayStart", game) == null, "unexpected playable receipt");
            Console.WriteLine("blocked");
            return 0;
        }
        if (mode == "switches" || mode == "slow-options")
        {
            Func<System.Diagnostics.ProcessStartInfo, bool> record = start =>
            {
                Check(!start.UseShellExecute && start.CreateNoWindow && start.WorkingDirectory == Path.GetDirectoryName(start.FileName), "unsafe start");
                Check(start.FileName == Path.Combine(game, "OblivionRemastered", "Binaries", "Win64", "argument_probe.exe"), "unexpected target");
                using (var child = System.Diagnostics.Process.Start(start))
                {
                    if (child.WaitForExit(mode == "slow-options" ? 95000 : 5000)) return child.ExitCode == 0;
                    child.Kill();
                    return false;
                }
            };
            Check((bool)Call(T("KompInstall"), "Launch", game, record), "play refused");
            return 0;
        }
        var planner = Call(T("KompPlanner"), "Load", bundle);
        var installer = Activator.CreateInstance(T("KompInstall"), Flags, null, new object[] { planner }, null);
        var state = Call(planner, "Inspect", game, false, false);
        if (mode == "recognize")
        {
            var copy = Call(T("Games"), "Describe", game, null);
            Console.WriteLine("view " + Member(copy, "Kind") + " planner " + Member(state, "Status")
                              + " play " + (Call(T("Games"), "PlayStart", game) != null));
            return 0;
        }
        object receipt = null;
        try { receipt = Call(T("KompPlanner"), "ReadJournal", game); }
        catch (TargetInvocationException) when (mode == "offer") { }   // a damaged receipt is one of its cases
        string edition = Environment.GetEnvironmentVariable("KOMP_EDITION") ?? "full", touch = Environment.GetEnvironmentVariable("KOMP_TOUCH");
        string language = Environment.GetEnvironmentVariable("KOMP_TEST_LANGUAGE") ?? "ru";
        string voice = Environment.GetEnvironmentVariable("KOMP_TEST_VOICE") ?? "original";
        var payload = Call(planner, "Payload", edition, language, voice);
        // The operations that meet a file of the player, and the reasons of a refusal.
        void Show(object plan)
        {
            foreach (var op in plan as IEnumerable ?? (IEnumerable)Member(plan, "Operations"))
            {
                string kind = (string)Member(op, "Kind"), seen = (string)Member(op, "Seen");
                if (kind == "conflict" || seen != null) Console.WriteLine("op " + kind + " " + Member(op, "Path") + " " + (Member(op, "Reason") ?? seen));
            }
        }
        var verify = new HashSet<string>(StringComparer.Ordinal);

        if (mode == "space")
            Console.WriteLine("space " + Call(T("KompPlanner"), "StagingBytes", game, bundle, payload, receipt, verify));
        else if (mode == "need")
            Console.WriteLine("need " + Member(Call(T("BuildUpdate"), "PrepareLocalVoice", game, bundle, "full", "ru", "original"), "Need"));
        else if (mode == "recover")
            Call(installer, "Recover", state);
        else if (mode == "hang" || mode == "hang-remove")
        {
            // Stops after so many changes of the game and waits to be killed by the stand.
            int wanted = int.Parse(args[4]), changes = 0;
            Action<int, int> step = (done, total) =>
            {
                if (!File.Exists(Path.Combine(game, ".komp/transaction/undo.json")) || ++changes != wanted) return;
                File.WriteAllText("checkpoint", "");
                System.Threading.Thread.Sleep(60000);
            };
            if (mode == "hang-remove")
            {
                var removal = Call(planner, "Plan", state, "remove", "clean", language);
                Check((bool)Member(removal, "Applicable"), "removal refused");
                Call(installer, "Apply", state, "remove", removal, step);
            }
            else Call(installer, "InstallChoice", state, edition, language, voice, step, null);
            throw new Exception("not killed");
        }
        else if (mode == "remove")
        {
            var plan = Call(planner, "Plan", state, "remove", "clean", language);
            Show(plan);
            Check((bool)Member(plan, "Applicable"), "removal refused");
            Call(installer, "Apply", state, "remove", plan, null);
        }
        else if (mode == "foresee")
        {
            int read = 0;
            Func<string, string> hash = file => { read++; return (string)Call(T("Komp"), "Hash", file); };
            Show(Call(planner, "Foresee", game, receipt, edition, language, voice, hash));
            Console.WriteLine("read " + read);
        }
        else if (mode == "offer" || mode == "no" || mode == "clean")
        {
            // args[4] is the folder of the launcher, args[5] the number of deleted files after which the process waits to be killed.
            var found = Call(T("OldPacks"), "Find", game, args[4]);
            Console.WriteLine("offer " + (found == null ? "nothing" : Member(found, "Bytes") + " " + string.Join(" ", ((IEnumerable)Member(found, "Names")).Cast<string>())));
            if (found == null || mode == "offer") return 0;
            Call(found, "Remember");
            if (mode == "no") return 0;
            Call(found, "Forget");
            Action<int, int> gone = (done, total) =>
            {
                if (args.Length < 6 || done != int.Parse(args[5])) return;
                File.WriteAllText("checkpoint", "");
                System.Threading.Thread.Sleep(60000);
            };
            var left = (string[])Call(T("OldPacks"), "Delete", game, args[4], Member(found, "Folders"), gone);
            Console.WriteLine("left " + left.Length + " " + string.Join(" ", left));
            return 0;
        }
        else if (mode == "rebuild")
        {
            // The pack folder lost its files. The launcher takes them back from the installed game.
            var sources = Call(T("Delta"), "FromCatalog", Member(planner, "Release"), payload);
            var plan = Call(T("Delta"), "MakePlan", sources, game, bundle, root, NewJob(), never, receipt, verify);
            Console.WriteLine("fetch " + ((ICollection)Member(plan, "Fetch")).Count + " copies " + Member(plan, "CopyBytes"));
            Call(T("Delta"), "Assemble", plan, null, bundle, NewJob(), never, "", Call(T("Delta"), "DownloadRoot", game), null);
        }
        else if (mode == "verify" || mode == "repair")
        {
            var audit = Call(planner, "Verify", game, receipt, NewJob(), never);
            var files = (IDictionary)Member(audit, "Files");
            Console.WriteLine("clean " + Member(audit, "Clean") + " stage " + Member(audit, "StageBytes") + " backup " + Member(audit, "BackupBytes"));
            foreach (var path in files.Keys) Console.WriteLine("dirty " + path);
            if (mode == "verify" && files.Count > 0)
            {
                // The same question the launcher asks before a repair: which pack files can still be trusted.
                var damaged = Array.CreateInstance(T("KompArtifact"), files.Count);
                int n = 0;
                foreach (var a in (IEnumerable)payload)
                    if (files.Contains((string)Member(a, "Path"))) { damaged.SetValue(a, n++); verify.Add((string)Member(a, "Sha256")); }
                var sources = Call(T("Delta"), "FromCatalog", Member(planner, "Release"), damaged);
                var plan = Call(T("Delta"), "MakePlan", sources, game, bundle, root, NewJob(), never, receipt, verify);
                Console.WriteLine("untrusted " + ((ICollection)Member(plan, "Fetch")).Count);
            }
            if (mode == "repair")
                Check((bool)Member(Call(installer, "InstallChoice", state, edition, language, voice, null, audit), "Applicable"), "repair refused");
        }
        else
        {
            string stop = args.Length > 4 ? Path.Combine(game, args[4]) : null;
            DateTime before = stop != null && File.Exists(stop) ? File.GetCreationTimeUtc(stop) : default;
            long size = stop != null && File.Exists(stop) ? new FileInfo(stop).Length : -1;
            bool stopped = false;
            Action<int, int> step = (done, total) =>
            {
                if (touch != null && File.Exists(Path.Combine(game, ".komp/transaction/undo.json")))
                {
                    string file = Path.Combine(game, touch);
                    if (Environment.GetEnvironmentVariable("KOMP_TOUCH_SAME") != "1") File.AppendAllText(file, "touched");
                    else
                        using (var f = new FileStream(file, FileMode.Open, FileAccess.ReadWrite, FileShare.None))
                        {
                            f.Seek(-1, SeekOrigin.End);
                            int last = f.ReadByte();
                            f.Seek(-1, SeekOrigin.End);
                            f.WriteByte((byte)~last);
                        }
                    touch = null;
                }
                if (stop == null || stopped || !File.Exists(Path.Combine(game, ".komp/transaction/undo.json"))) return;
                if (!File.Exists(stop) || new FileInfo(stop).Length == size) return;
                stopped = true;
                throw new IOException("stand stop");
            };
            try
            {
                var plan = Call(installer, "InstallChoice", state, edition, language, voice, step, null);
                Show(plan);
                Check(stop == null && (bool)Member(plan, "Applicable"), "installation: missed stop or refusal");
            }
            catch (TargetInvocationException ex) when (stopped && ex.InnerException.Message == "stand stop")
            {
                Check(!File.Exists(Path.Combine(game, ".komp/transaction/undo.json")), "undo record is left");
                Console.WriteLine("rolled back");
            }
        }
        Console.WriteLine("status " + Member(Call(planner, "Inspect", game, false, false), "Status"));
        return 0;
    }
}
