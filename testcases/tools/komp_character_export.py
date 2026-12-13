from pathlib import Path
import base64,struct,json,zlib,hashlib,sys
def verify(f):
    b=f.read_bytes()
    obj=json.loads(b)
    assert obj['ModName']=='KrinikOblivionCharacterSaver'
    print(f.name,len(b),obj['Name'],obj['RaceLabel'],obj['Origin'],obj.get('CreatedOn','—'),len(obj['FaceMorphValuesMap']))
    assert obj['OriginIndex'] in (0,1) and obj['Origin'] and obj['Race'] and obj['RaceLabel']
    assert len(obj['FaceMorphValuesMap'])>0 and obj['Sex'] in (0,1)
    if 'CreatedOn' in obj:
        import datetime
        assert datetime.date.fromisoformat(obj['CreatedOn']).isoformat()==obj['CreatedOn']
    png=base64.b64decode(obj['PortraitPNG'],validate=True)
    assert png[:8]==b'\x89PNG\r\n\x1a\n'
    assert struct.unpack_from('>2I',png,16)==(512,512)
    pos=8
    while pos<len(png):
        size,tag=struct.unpack_from('>I4s',png,pos)
        stop=pos+8+size
        assert zlib.crc32(png[pos+4:stop])==struct.unpack_from('>I',png,stop)[0]
        pos=stop+4
        if tag==b'IEND':break
    assert tag==b'IEND' and pos==len(png)
    print('PNG ok',len(png),hashlib.sha256(png).hexdigest()[:12])
    return obj
if __name__=='__main__':
    for name in sys.argv[1:]:
        verify(Path(name))