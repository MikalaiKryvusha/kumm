"""Launcher 0.6.0: does every line of Cyrodiil.txt fit the plate of a start. komp060_plate.py <folder of the launcher sources> <folder for the pictures>

The built EXE is loaded, its StartPlate gets all lines of both languages at 100, 150 and 300 percent and says how tall it becomes. One or two lines of
text are wanted, the slow start may have three. The widest line of each language and the two fixed ones are drawn. No window appears. Exit 1: a line is too
long, a line has no pair, or the two languages have not the same number of lines.
"""
from pathlib import Path
import subprocess as sp
import sys
import tempfile

K = Path(__file__).resolve().parents[2]
HOST = r"""using System;using System.Drawing;using System.IO;using System.Linq;using System.Reflection;using System.Windows.Forms;
static class H{[STAThread]static int Main(string[] a){var asm=Assembly.LoadFrom(a[0]);Console.OutputEncoding=new System.Text.UTF8Encoding(false);
var f=BindingFlags.Static|BindingFlags.Instance|BindingFlags.Public|BindingFlags.NonPublic;var lines=(string[][])asm.GetType("Cyrodiil",true).GetMethod("Lines",f).Invoke(null,null);
var ui=asm.GetType("Ui",true);var say=ui.GetMethod("T",f);var lang=ui.GetProperty("Current",f);
Console.WriteLine("lines "+lines.Length+" different "+lines.Select(l=>l[0]).Distinct().Count()+" "+lines.Select(l=>l[1]).Distinct().Count());int bad=0;
foreach(var l in lines)foreach(var half in l)if(half.Length==0||!half.EndsWith("…")&&!half.EndsWith("…»")){bad++;Console.WriteLine("ODD "+half);}
for(int en=0;en<2;en++){lang.SetValue(null,Enum.ToObject(lang.PropertyType,en),null);Func<string,string> t=k=>(string)say.Invoke(null,new object[]{k});
foreach(var zoom in new[]{1f,1.5f,3f}){var plate=(Control)Activator.CreateInstance(asm.GetType("StartPlate",true),true);var type=plate.GetType();
Func<string,int> tall=line=>{type.GetMethod("Say",f).Invoke(plate,new object[]{t("start.title"),line,t("m.cancel")});type.GetMethod("Arrange",f).Invoke(plate,new object[]{zoom,2000,2000});
return ((System.Collections.ICollection)type.GetField("notes",f).GetValue(plate)).Count;};
var rows=lines.Select(l=>l[en]).Select(l=>new{l,n=tall(l),h=plate.Height}).ToArray();
Console.WriteLine((en==0?"ru":"en")+" "+zoom*100+" %: "+string.Join(", ",rows.GroupBy(r=>r.n).OrderBy(g=>g.Key).Select(g=>g.Key+" row "+g.Count()+" lines, "+g.First().h+" px")));
foreach(var r in rows.Where(r=>r.n>2)){bad++;Console.WriteLine("LONG "+r.n+" "+r.l);}
if(zoom==3f)foreach(var s in new[]{rows.OrderBy(r=>-r.l.Length).First().l,rows[0].l,t("start.ready"),t("start.slow")}){tall(s);
using(var b=new Bitmap(plate.Width,plate.Height)){using(var form=new Form{BackColor=Color.SeaGreen,FormBorderStyle=FormBorderStyle.None,ClientSize=plate.Size,ShowInTaskbar=false}){
var at=plate.Location;plate.Location=Point.Empty;plate.Visible=true;form.Controls.Add(plate);form.CreateControl();plate.CreateControl();
plate.DrawToBitmap(b,new Rectangle(Point.Empty,b.Size));form.Controls.Remove(plate);}
b.Save(Path.Combine(a[1],(en==0?"ru":"en")+"_"+Math.Abs(s.GetHashCode()%1000)+".png"));}}}}
return bad==0?0:1;}}"""


def main():
    sources, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    out.mkdir(parents=True, exist_ok=True)
    sys.path.insert(0, str(K / "testcases/tools"))
    sys.argv = [sys.argv[0], str(sources)]
    from komp052_shared import APP, BUILD
    with tempfile.TemporaryDirectory(dir=K / ".work/tmp", ignore_cleanup_errors=True) as d:
        cs, exe = Path(d) / "plate.cs", Path(d) / "plate.exe"
        cs.write_text(HOST, "utf8")
        framework = BUILD["FRAMEWORK_DIR"]
        refs = [f"-r:{framework / name}" for name in ("System.dll", "System.Core.dll", "System.Drawing.dll", "System.Windows.Forms.dll")]
        sp.run([BUILD["find_csc"](), "-nologo", "-langversion:latest", "-platform:x64", "-out:" + str(exe), *refs, str(cs)], check=True)
        return sp.run([exe, APP, out]).returncode


if __name__ == "__main__":
    sys.exit(main())
