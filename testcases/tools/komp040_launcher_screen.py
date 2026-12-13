from pathlib import Path
import tempfile,subprocess,os,shutil
k=Path(__file__).resolve().parents[2]
src=k.parent/"OblivionRemastered/github/KrinikOblivionLauncher/bin/KrinikOblivionLauncher_0.4.0.exe"
w=k/".work/komp_research/launcher96"
w.mkdir(parents=True,exist_ok=True)
for lang,dpi,case in [('ru-RU',96,'interrupted'),('en-US',144,'interrupted'),('ru-RU',96,'invalid-journal'),('en-US',144,'invalid-journal')]:
    with tempfile.TemporaryDirectory(dir=w) as t:
        p=Path(t)
        exe=p/src.name
        shutil.copyfile(src,exe)
        (p/"OblivionRemastered.exe").write_bytes(b"fixture")
        (p/"OblivionRemastered/Binaries/Win64").mkdir(parents=True)
        (p/"OblivionRemastered/Content/Dev/ObvData/Data").mkdir(parents=True)
        (p/"OblivionRemastered/Binaries/Win64/OblivionRemastered-Win64-Shipping.exe").write_bytes(b"fixture")
        (p/".komp/transaction").mkdir(parents=True)
        if case=="interrupted":
            (p/".komp/transaction/undo.json").write_text("[]","utf8")
        else:
            (p/".komp/installation.json").write_text("broken","utf8")
        out=w/f"{case}-{lang}.png"
        env=dict(os.environ,TEMP=str(p),TMP=str(p),KRINIK_LAUNCHER_FEED="http://127.0.0.1:1/",KRINIK_LAUNCHER_STATE_DIR=str(p/"state"),
                 KRINIK_LAUNCHER_DRY="1",KRINIK_LAUNCHER_NOACTIVATE="1",KRINIK_LAUNCHER_SYSTEM_LANG=lang,KRINIK_LAUNCHER_SNAPSHOT=f"{out};{dpi}")
        opts=subprocess.STARTUPINFO()
        opts.dwFlags|=subprocess.STARTF_USESHOWWINDOW
        opts.wShowWindow=0
        subprocess.run([exe],env=env,cwd=p,timeout=22,check=True,startupinfo=opts)
        log=(p/"KrinikOblivionLauncher.log").read_text("utf-8-sig")
        assert case in log and out.stat().st_size>10000,log[-600:]
        print(lang,dpi,out)
