"""Assemble the five 24 fps KOMP shots from the game window. No desktop or game audio is used."""
import json
from pathlib import Path
import subprocess as sp
import sys
import tempfile

clips, project, music, output = map(Path, sys.argv[1:5])
logo = project / "github/design/assets/komp-logo-white.webp"
output.mkdir(parents=True, exist_ok=True)
shots = ['panorama','forest','marsh','mountains','city']
fps = 24


def encode(*args):
    sp.run(['ffmpeg','-hide_banner','-loglevel','error','-nostdin','-y',*map(str,args)],check=True)


def check(src):
    info=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries',
        'stream=width,height,r_frame_rate,nb_frames','-of','json',str(src)]))['streams'][0]
    if (info['width'],info['height'],info['r_frame_rate'],int(info['nb_frames'])) != (3840,2160,'24/1',624):
        raise ValueError(f'{src}: {info}')


for name in shots:
    check(clips/(name+'.mp4'))
master=output/'Krinik_Oblivion_0.4.0_4K.mp4'
with tempfile.TemporaryDirectory(dir=output) as temp:
    td=Path(temp)
    for i,name in enumerate(shots):
        print('Cut',name,flush=True)
        start,count=[(5,612),(72,480),(72,480),(72,480),(6,611)][i]
        fade='fade=in:s=0:n=9,fade=out:s=%d:n=9'%(count-9)
        args=['-i',clips/(name+'.mp4')]
        filt=f'[0:v]trim=start_frame={start}:end_frame={start+count},setpts=PTS-STARTPTS,setsar=1,format=yuv420p'
        if i in (0,4):
            args+=['-loop','1','-framerate','24','-i',logo]
            bg='fade=in:s=86:n=56,fade=out:s=603:n=9' if i==0 else 'fade=in:s=0:n=9,fade=out:s=472:n=58'
            fg='fade=in:s=0:n=15:alpha=1,fade=out:s=96:n=35:alpha=1' if i==0 else 'fade=in:s=484:n=36:alpha=1,fade=out:s=579:n=31:alpha=1'
            filt+=f',{bg}[base];[1:v]format=rgba,{fg}[brand];[base][brand]overlay=(W-w)/2:(H-h)/2:shortest=1[out]'
        else:
            filt+=f',{fade}[out]'
        encode(*args,'-filter_complex',filt,'-map','[out]','-an','-frames:v',count,'-r',24,'-c:v','h264_nvenc',
               '-preset','p6','-tune','hq','-rc','vbr','-cq','15','-b:v','48M','-maxrate','80M','-bufsize','120M',
               '-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',td/f'{i}.mp4')
    listing=td/'edit.txt'
    listing.write_text(''.join(f"file '{i}.mp4'\n" for i in range(len(shots))),encoding='utf-8')
    encode('-f','concat','-safe','1','-i',listing,'-i',music,'-map','0:v:0','-map','1:a:0','-c:v','copy',
           '-af','afade=t=in:st=0:d=0.25,afade=t=out:st=108.8:d=2.1','-c:a','aac','-b:a','256k',
           '-metadata','title=Krinik Oblivion Mod Pack | Cyrodiil','-metadata','artist=Krinik',
           '-movflags','+faststart',master)
print('README copy',flush=True)
encode('-i',master,'-vf','scale=1920:1080:flags=lanczos','-c:v','h264_nvenc','-preset','p7','-tune','hq',
       '-rc','vbr','-multipass','fullres','-b:v','3100k','-maxrate','4250k','-bufsize','6200k',
       '-spatial-aq','1','-temporal-aq','1','-rc-lookahead','30','-pix_fmt','yuv420p',
       '-c:a','aac','-b:a','160k','-movflags','+faststart',output/'Cyrodiil.mp4')
