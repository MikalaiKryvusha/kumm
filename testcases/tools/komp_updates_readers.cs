// What a published launcher decides about a feed. Binds its own methods by reflection: no window, no network, no game folder.
// readers.exe <launcher.exe> <feed.json> <inventory.json> <game fingerprint> <launcher version> <installed pack version> [<folder with catalog.json>]
using System;
using System.Collections;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Reflection;

class Readers
{
    const BindingFlags F = BindingFlags.Public | BindingFlags.NonPublic | BindingFlags.Static | BindingFlags.Instance;
    static Assembly app;
    static Type T(string name) => app.GetType(name, true);
    static object Do(Type t, object self, string method, params object[] args)
    {
        try { return t.GetMethods(F).Single(m => m.Name == method && m.GetParameters().Length == args.Length).Invoke(self, args); }
        catch (TargetInvocationException e) { throw e.InnerException; }
    }
    static object Get(object o, string name) => o.GetType().GetField(name, F)?.GetValue(o) ?? o.GetType().GetProperty(name, F)?.GetValue(o);

    static int Main(string[] a)
    {
        Console.OutputEncoding = new System.Text.UTF8Encoding(false);
        app = Assembly.LoadFile(Path.GetFullPath(a[0]));
        Do(T("Ui"), null, "Init");
        var feed = Do(T("Feed"), null, "Parse", File.ReadAllText(a[1]));
        var target = Do(feed.GetType(), feed, "BuildFor", a[3]);
        var newest = target == null ? "none" : (string)Get(target, "Tag");
        Func<string> decide = () => Do(T("Delivery"), null, "Decide", feed, a[4], target, a[5]).ToString();
        string why = "", action = decide();
        if (action == "Unavailable" && target != null && (bool)Do(T("Delivery"), null, "Available", target))
        {
            // The window does the same: it reads the inventory first and only then offers the pack.
            try
            {
                var bytes = File.ReadAllBytes(a[2]);
                target.GetType().GetField("CheckedInventory", F).SetValue(target, Do(T("Feed"), null, "CheckInventory", target, bytes));
            }
            catch (Exception e)
            {
                why = " | " + e.GetType().Name + ": " + e.Message;
                target.GetType().GetField("RejectedInventory", F).SetValue(target, true);
            }
            action = decide();
        }
        else if (action == "Unavailable") why = " | the feed gives no usable base";
        Console.WriteLine(newest + " " + action + why);
        if (action != "Pack" || a.Length < 7) return 0;
        var m = Do(T("Delta"), null, "Parse", File.ReadAllText(a[2]));
        var assets = ((IEnumerable)Get(Do(T("Delivery"), null, "Resolve", target, m), "Assets")).Cast<object>().ToDictionary(x => (string)Get(x, "Name"), x => (string)Get(x, "Url"));
        var planner = Do(T("KompPlanner"), null, "Load", a[6]);
        foreach (var edition in new[] { "fixed", "full" }) foreach (var lang in new[] { "en", "ru" }) foreach (var voice in new[] { "original", "SynthVoiceRu" })
        {
            var files = Do(planner.GetType(), planner, "Payload", edition, lang, voice);
            var chosen = Do(T("Delta"), null, "Select", m, files);
            var from = new SortedDictionary<string, long>();
            var seen = new HashSet<string>();
            foreach (var e in (IEnumerable)Get(chosen, "Files"))
            {
                object[] units = Get(e, "Asset") != null ? new[] { e } : Get(e, "Group") != null
                    ? new[] { ((IDictionary)Get(chosen, "Groups"))[Get(e, "Group")] } : ((IEnumerable)Get(e, "Parts")).Cast<object>().ToArray();
                foreach (var u in units)
                {
                    var name = (string)Get(u, "Asset");
                    if (!seen.Add(name)) continue;
                    var tag = assets[name].Split('/').Reverse().Skip(1).First();
                    from.TryGetValue(tag, out long sum);
                    from[tag] = sum + (long)Get(u, "Size");
                }
            }
            Console.WriteLine("  " + edition + "/" + lang + "/" + voice + " " + string.Join(" ", from.Select(p => p.Key + "=" + p.Value)));
        }
        return 0;
    }
}
