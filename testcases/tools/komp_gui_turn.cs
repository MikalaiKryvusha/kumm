// UAssetGUI one at a time on this machine. This program stands where UAssetGUI.exe stood, the real one lies beside it in real\UAssetGUI.exe.
// A call with words (tojson, fromjson) takes the turn, runs the real program with the very same words and gives back its exit code. The window, a call without words, takes no turn.
// Why: two at once gave a table without rows on 22 December 2026. The turn is a mutex of Windows: it falls free by itself when its holder dies.
// The real program lives in a job that ends with this one. A caller that gives up and kills us takes the real program along, so nobody works on behind the next turn.
// Built, tried and put in place by komp_gui_turn.py. [TESTED: see the cases in that file]
using System;
using System.ComponentModel;
using System.Diagnostics;
using System.IO;
using System.Reflection;
using System.Runtime.InteropServices;
using System.Threading;

static class Turn
{
    [DllImport("kernel32.dll", SetLastError = true)] static extern IntPtr CreateJobObject(IntPtr security, string name);
    [DllImport("kernel32.dll", SetLastError = true)] static extern bool SetInformationJobObject(IntPtr job, int kind, ref Limits limits, int size);
    [DllImport("kernel32.dll", SetLastError = true)] static extern bool AssignProcessToJobObject(IntPtr job, IntPtr process);
    [DllImport("kernel32.dll")] static extern IntPtr GetCurrentProcess();

    // JOBOBJECT_EXTENDED_LIMIT_INFORMATION, only the flags are used.
    [StructLayout(LayoutKind.Sequential)]
    struct Limits
    {
        public long ProcessTime, JobTime;
        public uint Flags;
        public UIntPtr MinimumSet, MaximumSet;
        public uint ActiveProcesses;
        public UIntPtr Affinity;
        public uint Priority, Scheduling;
        public ulong ReadCount, WriteCount, OtherCount, ReadBytes, WriteBytes, OtherBytes;
        public UIntPtr ProcessMemory, JobMemory, PeakProcess, PeakJob;
    }
    const int ExtendedLimits = 9;
    const uint KillOnClose = 0x2000;

    // The words as they came, quotes and all: everything behind the name of the program in the command line.
    static string Words()
    {
        string line = Environment.CommandLine;
        int end = line.StartsWith("\"") ? line.IndexOf('"', 1) + 1 : line.IndexOf(' ');
        return end <= 0 ? "" : line.Substring(end).TrimStart();
    }

    static int Main(string[] args)
    {
        string real = Path.Combine(Path.GetDirectoryName(Assembly.GetExecutingAssembly().Location), "real", "UAssetGUI.exe");
        var start = new ProcessStartInfo(real, Words()) { UseShellExecute = false };
        if (args.Length == 0) { Process.Start(start); return 0; }

        // This process joins the job itself, so the child is in it from its first moment. The handle stays open until we end, by ourselves or killed.
        IntPtr job = CreateJobObject(IntPtr.Zero, null);
        var limits = new Limits { Flags = KillOnClose };
        if (job == IntPtr.Zero || !SetInformationJobObject(job, ExtendedLimits, ref limits, Marshal.SizeOf(typeof(Limits))) || !AssignProcessToJobObject(job, GetCurrentProcess()))
            throw new Win32Exception();

        using (var turn = new Mutex(false, Environment.GetEnvironmentVariable("KOMP_GUI_TURN") ?? @"Global\KrinikUAssetGUI"))
        {
            try { turn.WaitOne(); }
            catch (AbandonedMutexException) { }     // its last holder died, the turn is ours all the same
            try
            {
                using (var child = Process.Start(start)) { child.WaitForExit(); return child.ExitCode; }
            }
            finally { turn.ReleaseMutex(); }
        }
    }
}
