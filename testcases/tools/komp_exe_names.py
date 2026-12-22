# List every name in the Oblivion Remastered executable that contains a word, narrow and wide text.
# Usage: python -I -X utf8 komp_exe_names.py <exe> <word> ...
# A name proves that the text exists in the file, not that the game calls it. Reads the file only.
import mmap
import re
import sys

with open(sys.argv[1], 'rb') as f:
    m = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ)
    for word in sys.argv[2:]:
        found = set()
        narrow = re.escape(word.encode())
        for x in re.finditer(rb'[\x20-\x7e]{0,60}' + narrow + rb'[\x20-\x7e]{0,60}', m):
            found.add(x.group().decode())
        wide = re.escape(word.encode('utf-16le'))
        for x in re.finditer(rb'(?:[\x20-\x7e]\x00){0,60}' + wide + rb'(?:[\x20-\x7e]\x00){0,60}', m):
            found.add('wide ' + x.group().decode('utf-16le'))
        print(f'== {word}: {len(found)}')
        for name in sorted(found):
            print(name)
