// Stand for FeedbackReport.cs. Compile with .NET Framework csc, /langversion:5,
// /r:System.IO.Compression.dll /r:System.IO.Compression.FileSystem.dll.
using System;
using System.Collections.Generic;
using System.IO;
using System.IO.Compression;
using System.Linq;
using System.Text;
using Krinik.Feedback;

internal static class FeedbackReportStand
{
    static int checks, failures;
    static readonly Encoding Utf8 = new UTF8Encoding(false);

    static void Check(bool condition, string description)
    {
        checks++;
        if (!condition) failures++;
        Console.WriteLine((condition ? "PASS " : "FAIL ") + description);
    }

    static string Put(string root, string relative, string text)
    {
        var path = Path.Combine(root, relative);
        Directory.CreateDirectory(Path.GetDirectoryName(path));
        File.WriteAllText(path, text, Utf8);
        return path;
    }

    static void Crash(string saved, string name, int days, string xml)
    {
        var folder = Path.Combine(saved, "Crashes", name);
        Put(folder, "CrashContext.runtime-xml", xml);
        Put(folder, "minidump.dmp", "PRIVATE_DUMP");
        Directory.SetLastWriteTimeUtc(folder, DateTime.UtcNow.AddDays(-days));
    }

    static int Main(string[] args)
    {
        if (args.Length != 1 || !Directory.Exists(args[0]))
            throw new ArgumentException("Supply an existing disposable stand directory.");
        var root = Path.Combine(Path.GetFullPath(args[0]), "report-" + Guid.NewGuid().ToString("N"));
        var game = Path.Combine(root, "game");
        var saved = Path.Combine(root, "documents", "Saved");
        var win = Path.Combine(game, @"OblivionRemastered\Binaries\Win64");
        Directory.CreateDirectory(root);
        Console.WriteLine(root);

        var empty = FeedbackReport.Collect(game, saved, null, "0.1.0");
        Check(empty.Files.Keys.SequenceEqual(new[]{"summary.txt"}), "Missing roots produce summary only");
        var sources = new Dictionary<string,string> {
            {"mods/ue4ss.log", Put(win, @"ue4ss\UE4SS.log", "UE4SS_REACHED")},
            {"mods/mainspring.log", Put(win, @"MSPR\logs\MSPR.log", "MSPR_REACHED")},
            {"mods/perffix.log", Put(win, "OblivionPerfFix.log", "PERFFIX_REACHED")},
            {"mods/magicloader.log", Put(game, @"MagicLoader\Log.txt", "MAGIC_REACHED")},
            {"mods/nl-tag-remover.log", Put(win, @"OBSE\Plugins\NLTagRemover.log", "NL_REACHED")},
            {"mods/faster-sleep-wait.log", Put(win, @"OBSE\Plugins\FasterSleepWait.log", "WAIT_REACHED")},
            {"game/obse64.log", Put(saved, @"..\OBSE\Logs\obse64.txt", "OBSE_REACHED")},
            {"game/obse64-loader.log", Put(saved, @"..\OBSE\Logs\obse64_loader.txt", "LOADER_REACHED")},
            {"pack/plugins.txt", Put(game, @"OblivionRemastered\Content\Dev\ObvData\Data\Plugins.txt", "Example.esp")},
            {"pack/launcher-game.log", Put(game, @".komp\launcher.log", "APPLY_REACHED")},
            {"pack/launcher.log", Put(root, @"portable\KOMP-logs\launcher.log", "WINDOW_REACHED")}
        };
        Put(game, @".komp\installation.json", "{\"profile\":\"full\",\"language\":\"en\",\"version\":\"0.1.0\",\"unrelated\":\"PRIVATE_JOURNAL\"}");
        Put(saved, @"..\OBSE\obse64.log", "PRIVATE_STALE_OBSE");
        Put(saved, @"..\OBSE\obse64_loader.log", "PRIVATE_STALE_LOADER");
        Put(saved, @"SaveGames\Character.sav", "PRIVATE_SAVE");
        Put(saved, @"Logs\Other.log", "PRIVATE_OTHERLOG");
        const string xml = "<FGenericCrashContext><RuntimeProperties><CrashType>Crash</CrashType><ErrorMessage>{0}</ErrorMessage><EngineVersion>5.3.2</EngineVersion><BuildConfiguration>Shipping</BuildConfiguration><CommandLine>PRIVATE_COMMAND</CommandLine></RuntimeProperties></FGenericCrashContext>";
        Crash(saved, "UECC-SampleA", 0, String.Format(xml, "FIRST_CRASH"));
        Crash(saved, "UECC-SampleB", 1, String.Format(xml, "SECOND_CRASH"));
        Crash(saved, "UECC-SampleC", 2, String.Format(xml, "THIRD_CRASH"));
        Crash(saved, "UECC-SampleD", 3, String.Format(xml, "PRIVATE_OLDER"));
        Crash(saved, "UECC-Expired", 8, String.Format(xml, "PRIVATE_EXPIRED"));
        Crash(saved, "NotACrash", 0, String.Format(xml, "PRIVATE_FOLDER"));
        var fakeSteamId = "7656119" + new string('7',10);
        string[] confidential = {
            "Authorization: Bearer PRIVATE_BEARER", "password=PRIVATE_PASSWORD", "token=PRIVATE_TOKEN",
            "API_KEY=PRIVATE_API", "Cookie: PRIVATE_COOKIE", "AccountId=PRIVATE_ACCOUNT",
            @"Load D:\Users\PRIVATE_OWNER\Games", @"Load \\PRIVATE_HOST\path",
            "https://example.invalid/PRIVATE_URL", "LogNet: RemoteHost 192.0.2.19",
            "LogHttp: Warning: libcurl info message (Trying 198.51.100.27:443)",
            "contact PRIVATE_MAIL@example.invalid", "Steam "+fakeSteamId,
            "id 01234567-89ab-cdef-0123-456789abcdef", "Save PRIVATE_SAVENAME.sav"
        };
        var padding = String.Concat(Enumerable.Repeat(new string('p', 95) + "\n", 3000));
        var content = "PRIVATE_OMITTED_PREFIX\n" + padding + "LOCKED_TAIL\n" + new string('z', 4400)
            + "PRIVATE_LONG\n" + String.Join("\n", confidential) + "\nGame version 1.512.105.0\n";
        var log = Put(saved, @"Logs\OblivionRemastered.log", content);
        sources["game/oblivion.log"] = log;
        var output = Path.Combine(root, "report.zip");
        const string comment = "A fixture player's own note. Проверка записи.";
        FeedbackReport report;
        using (var writer = new FileStream(log, FileMode.Open, FileAccess.Write, FileShare.Read))
            report = FeedbackReport.Collect(game, saved, sources["pack/launcher.log"], "0.1.0");
        Check(report.Files["game/oblivion.log"].Contains("LOCKED_TAIL"), "Reads active game log shared by a writer");
        foreach (var source in sources.Where(s=>s.Key!="game/oblivion.log"))
            Check(report.Files[source.Key].TrimEnd() == File.ReadAllText(source.Value), "Reads intended source for " + source.Key);
        Check(report.Files["game/oblivion.log"].Length < 210000 && !report.Files["game/oblivion.log"].Contains("PRIVATE_OMITTED_PREFIX"), "Oversized log retains only its tail");
        Check(report.Files["game/oblivion.log"].Contains("1.512.105.0"), "Normal game version remains readable");
        Check(!report.Files["game/oblivion.log"].Contains("198.51.100.27"), "HTTP transport diagnostics redact the peer address");
        Check(report.Files["summary.txt"].Contains("profile: full") && report.Files["summary.txt"].Contains("language: en"), "Receipt exposes only expected profile values");
        var expectedNames = sources.Keys.Concat(new[]{"crashes/1.txt","crashes/2.txt","crashes/3.txt","summary.txt","feedback.txt"}).OrderBy(x=>x, StringComparer.Ordinal);
        report.Save(output, comment);
        using (var zip = ZipFile.OpenRead(output))
        {
            Check(zip.Entries.Select(e=>e.FullName).OrderBy(x=>x,StringComparer.Ordinal).SequenceEqual(expectedNames), "ZIP contains exact approved names, no saves or dumps");
            foreach (var e in zip.Entries)
                using (var r = new StreamReader(e.Open()))
                {
                    var actual = r.ReadToEnd();
                    Check(actual == (e.FullName=="feedback.txt" ? comment : report.Files[e.FullName]), "Preview matches ZIP " + e.FullName);
                    Check(!new[]{"PRIVATE_", "192.0.2.19", fakeSteamId,"01234567-89ab-cdef-0123-456789abcdef"}.Any(actual.Contains), "Privacy canaries absent " + e.FullName);
                }
        }
        Check(report.Files["crashes/1.txt"].Contains("FIRST_CRASH") && report.Files["crashes/3.txt"].Contains("THIRD_CRASH"), "Newest three recent crash descriptions in time order");
        // The current helper creates a new dated archive for each submission.
        // Even a filename collision must not destroy the previous report.
        byte[] first = File.ReadAllBytes(output);
        bool refused = false;
        try { report.Save(output, ""); } catch (IOException) { refused = true; }
        Check(refused && File.ReadAllBytes(output).SequenceEqual(first), "A name collision preserves the previous archive");
        var second = Path.Combine(root, "second.zip");
        report.Save(second, "");
        using (var zip = ZipFile.OpenRead(second))
            Check(zip.GetEntry("feedback.txt")==null && zip.GetEntry("summary.txt")!=null, "A new report without a note cannot reuse the previous note");
        var other = Path.Combine(root, "other", "Saved");
        Crash(other, "UECC-Long", 0, new string('x', 210000));
        Crash(other, "UECC-Broken", 1, "<RuntimeProperties>");
        Crash(other, "UECC-TooOld", 8, String.Format(xml, "PRIVATE_EXPIRED"));
        var skipped = FeedbackReport.Collect(null, other, null, "0.1.0");
        Check(!skipped.Files.Keys.Any(k=>k.StartsWith("crashes/")), "Oversized, malformed and expired crash XML omitted");
        Crash(other, "UECC-Missing", 2, "");
        File.Delete(Path.Combine(other, @"Crashes\UECC-Missing\CrashContext.runtime-xml"));
        Directory.SetLastWriteTimeUtc(Path.Combine(other, @"Crashes\UECC-Missing"), DateTime.UtcNow.AddDays(-2));
        Crash(other, "UECC-Readable", 3, String.Format(xml, "READABLE_RECENT_CRASH"));
        var fallback = FeedbackReport.Collect(null, other, null, "0.1.0");
        Check(fallback.Files.Values.Any(v=>v.Contains("READABLE_RECENT_CRASH")), "Retains available recent crash description when the three newest folders lack readable XML");
        File.Delete(sources["mods/magicloader.log"]);
        using (var exclusive = new FileStream(sources["mods/mainspring.log"], FileMode.Open, FileAccess.Write, FileShare.None))
        {
            var partial = FeedbackReport.Collect(game, null, null, "0.1.0");
            Check(!partial.Files.ContainsKey("mods/magicloader.log") && !partial.Files.ContainsKey("mods/mainspring.log")
                && partial.Files.ContainsKey("mods/ue4ss.log") && partial.Files["summary.txt"].Contains("mainspring.log unavailable"),
                "Missing optional and exclusively locked logs leave the other sources available");
        }
        // The stack of a crash, KUMM bug 307: the newest three of each writer out of the last seven days, an empty file and a dump stay out, a private word
        // is cleaned.
        Put(win, "OblivionPerfFix-crash.txt", "");
        Put(win, "OblivionPerfFix-crash.1.txt", "PERFFIX_STACK " + Environment.UserName);
        Put(win, @"MSPR\logs\crash-1.dmp", "PRIVATE_DUMP");
        for (int i = 1; i <= 4; i++)
            File.SetLastWriteTimeUtc(Put(win, @"MSPR\logs\crash-2026122" + i + "-000000.txt", "STACK_" + i), DateTime.UtcNow.AddDays(i - 7));
        File.SetLastWriteTimeUtc(Put(win, "OblivionPerfFix-crash.2.txt", "OLD_STACK"), DateTime.UtcNow.AddDays(-8));
        var fallen = FeedbackReport.Collect(game, null, null, "0.1.0").Files;
        Check(String.Join(" ", fallen.Keys.Where(k => k.StartsWith("crash/")).OrderBy(k => k, StringComparer.Ordinal))
            == "crash/OblivionPerfFix-crash.1.txt crash/crash-20261222-000000.txt crash/crash-20261223-000000.txt crash/crash-20261224-000000.txt",
            "The newest three crash reports of each writer, none older than a week, no empty file and no dump");
        Check(fallen["crash/OblivionPerfFix-crash.1.txt"].Contains("PERFFIX_STACK") && !fallen["crash/OblivionPerfFix-crash.1.txt"].Contains(Environment.UserName),
            "A crash report is cleaned like every other file");
        // Launcher 0.6.0 keeps a copy of the receipt. A lost or a damaged one must not read «not installed» in the letter.
        string receipt = Path.Combine(game, @".komp\installation.json"), whole = File.ReadAllText(receipt);
        Put(game, @".komp\installation.copy.json", whole.Replace("0.1.0", "0.2.0"));
        Check(FeedbackReport.Collect(game, null, null, "0.1.0").PackVersion == "0.1.0", "A sound receipt is read, not its copy");
        File.WriteAllText(receipt, new string('\0', whole.Length));
        var damaged = FeedbackReport.Collect(game, null, null, "0.1.0");
        Check(damaged.HasReceipt && damaged.PackVersion == "0.2.0" && damaged.Profile == "full", "A damaged receipt: the copy is read");
        File.Delete(receipt);
        var lost = FeedbackReport.Collect(game, null, null, "0.1.0");
        Check(lost.HasReceipt && lost.PackVersion == "0.2.0" && lost.Language == "en", "A lost receipt: the copy is read");
        File.Delete(Path.Combine(game, @".komp\installation.copy.json"));
        Check(!FeedbackReport.Collect(game, null, null, "0.1.0").HasReceipt, "Neither: nothing is installed");
        Check(!Directory.EnumerateFiles(root,"*.tmp").Any(), "No temporary ZIP left behind");
        Console.WriteLine("{0} checks, {1} failures", checks, failures);
        return failures == 0 ? 0 : 1;
    }
}
