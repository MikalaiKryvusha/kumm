# For every crash dump at 0x48C4D94: read FString.Num from the stack slot r15 points at.
import glob,os,struct,sys
for p in sorted(glob.glob(os.path.expanduser('~/Documents/My Games/Oblivion Remastered/Saved/Crashes/*/UEMinidump.dmp')),key=os.path.getmtime):
    d=open(p,'rb').read(); ns,rva=struct.unpack_from('<II',d,8); st={}
    for i in range(ns):
        t,s,r=struct.unpack_from('<III',d,rva+i*12); st[t]=(s,r)
    if 6 not in st: continue
    r=st[6][1]; addr=struct.unpack_from('<Q',d,r+8+16)[0]; info=struct.unpack_from('<Q',d,r+8+32+8)[0]
    if info!=0x96: continue
    cs,cr=struct.unpack_from('<II',d,r+8+152)
    R15=struct.unpack_from('<Q',d,cr+0xF0)[0]; RIP=struct.unpack_from('<Q',d,cr+0xF8)[0]
    mr=st[5][1]; out=None
    for i in range(struct.unpack_from('<I',d,mr)[0]):
        a,sz,o=struct.unpack_from('<QII',d,mr+4+i*16)
        if a<=R15<a+sz-16: out=struct.unpack_from('<QII',d,o+R15-a)
    import time
    print(time.strftime('%d.%m %H:%M:%S',time.localtime(os.path.getmtime(p))),hex(RIP&0xffffff),'chars without terminator:',out and out[1]-1)
