// Whose Russian voices the setup window names. Case L9 of plans/launcher052_disk_space.md, compiled together with the launcher sources.
using System;
using System.Diagnostics;
using System.IO;
using System.Linq;
using System.Reflection;
using System.Threading;
using System.Windows.Forms;

static class VoiceName
{
    const BindingFlags Flags = BindingFlags.Instance | BindingFlags.NonPublic | BindingFlags.Public;
    static object Field(object owner, string name) => owner.GetType().GetField(name, Flags).GetValue(owner);
    static void Check(bool good, string text) { if (!good) throw new Exception(text); Console.WriteLine("PASS " + text); }

    // args: folder for the pictures. Every game-<version> folder beside the program is a made-up game with that pack installed.
    [STAThread] static void Main(string[] args)
    {
        if (!File.Exists("fixture-only") || !KrinikOblivionLauncher.Dry) throw new Exception("stand only");
        Application.EnableVisualStyles();
        Ui.Init();
        foreach (var folder in Directory.GetDirectories(Environment.CurrentDirectory, "game-*"))
        {
            string version = Path.GetFileName(folder).Substring(5);
            string full = version == "0.4.3" ? "GarikGrea" : "SynthVoiceRu";
            Games.Choose(folder);
            var launcher = new Launcher();
            using (var form = launcher.Form)
            {
                form.ShowInTaskbar = false; form.Opacity = 0; form.Show();
                var clock = Stopwatch.StartNew();
                while ((bool)Field(launcher, "searching") || !(bool)Field(launcher, "feedDone"))
                {
                    Application.DoEvents(); Thread.Sleep(10);
                    if (clock.ElapsedMilliseconds > 15000) throw new Exception("startup");
                }
                var dialog = (SetupDialog)Field(launcher, "setup");
                foreach (var ui in new[] { Ui.Lang.Ru, Ui.Lang.En })
                {
                    Ui.Set(ui);
                    string word = ui == Ui.Lang.Ru ? "Русская" : "Russian";
                    // The way of the player: the button that opens the settings of the installed pack.
                    typeof(Launcher).GetMethod("OpenSettings", Flags).Invoke(launcher, null);
                    Check(dialog.Visible && dialog.SeparateVoice && dialog.Target == "full", version + " settings are open");
                    Check(dialog.VoiceLabel("ru") == word + " (" + full + ")", version + " Full · " + dialog.VoiceLabel("ru"));
                    dialog.ToggleList(true);
                    Check(dialog.ItemLabel("ru") == dialog.VoiceLabel("ru"), version + " the list says the same");
                    form.SaveSnapshot(Path.Combine(args[0], version + "_" + ui + "_full.png"));
                    dialog.PickTarget("fixed");
                    Check(dialog.VoiceLabel("ru") == word + " (SynthVoiceRu)", version + " Fixed · " + dialog.VoiceLabel("ru"));
                    form.SaveSnapshot(Path.Combine(args[0], version + "_" + ui + "_fixed.png"));
                    dialog.PickTarget("full");
                    Check(dialog.VoiceLabel("ru") == word + " (" + full + ")", version + " Full again");
                    dialog.Cancel();
                }
                // First installation, nothing of the pack on the disk: the names come from the checked list of the offered release.
                Directory.Delete(Path.Combine(folder, "Krinik_Oblivion_Mod_Pack_" + version.Replace('.', '_')), true);
                var offer = new Feed.Release { Tag = "v" + version, Number = ReleaseNumber.Parse(version), VoiceChoices = true, CheckedInventory = File.ReadAllBytes("list-" + version + ".json") };
                typeof(Launcher).GetMethod("OpenSetup", Flags).Invoke(launcher, new object[] { offer });
                Check(dialog.Visible && dialog.Installing && dialog.SeparateVoice && dialog.Target == "full", version + " first installation is open");
                Check(dialog.VoiceLabel("ru") == "Russian (" + full + ")", version + " first installation · " + dialog.VoiceLabel("ru"));
                dialog.PickTarget("fixed");
                Check(dialog.VoiceLabel("ru") == "Russian (SynthVoiceRu)", version + " first installation, Fixed · " + dialog.VoiceLabel("ru"));
                dialog.Cancel();
                dialog.OpenForm(true, form.Picture(dialog), form.Zoom, folder, "full", "ru", null, "SynthVoiceRu", true);
                Check(dialog.VoiceLabel("ru") == "Russian (SynthVoiceRu)" && dialog.VoiceLabel("en") == "English (original)", version + " no pack known");
                dialog.Cancel();
            }
        }
    }
}
