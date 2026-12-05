# edid_read.py — READ-ONLY decode of the TV EDID override written by CRU: preferred timing, detailed timings, 4K VICs, the HDMI 2.1 FRL limit.
# Why: 2026-12-05 — DSR counted from 4096x2160 (VIC 98, 24 Hz only) and games fell to 24 Hz; the owner keeps Max FRL 40 Gbps for his cable. Writes nothing.
# [TESTED: 2026-12-05 · decoded the live override: preferred 3840x2160@60, VIC 98 4096x2160@24, Max_FRL 40 Gbps · testcases/reports/2026-12-05_vivisector-fc3-crashes.md run 7]
import winreg

KEY = r'SYSTEM\CurrentControlSet\Enum\DISPLAY\XXX9615\5&edac6b3&0&UID4352\Device Parameters\EDID_OVERRIDE'
FRL = {0: 'none', 1: '9 Gbps (3G3L)', 2: '18 Gbps (6G3L)', 3: '24 Gbps (6G4L)', 4: '32 Gbps (8G4L)', 5: '40 Gbps (10G4L)', 6: '48 Gbps (12G4L)'}
VIC_4K = {93: '3840x2160@24', 94: '3840x2160@25', 95: '3840x2160@30', 96: '3840x2160@50', 97: '3840x2160@60', 117: '3840x2160@100', 118: '3840x2160@120',
          98: '4096x2160@24', 99: '4096x2160@25', 100: '4096x2160@30', 101: '4096x2160@50', 102: '4096x2160@60', 218: '4096x2160@100', 219: '4096x2160@120'}

def dtd(b, o):
    clk = (b[o] | b[o + 1] << 8) * 10
    if clk == 0:
        return None
    h = b[o + 2] | (b[o + 4] & 0xF0) << 4
    hb = b[o + 3] | (b[o + 4] & 0x0F) << 8
    v = b[o + 5] | (b[o + 7] & 0xF0) << 4
    vb = b[o + 6] | (b[o + 7] & 0x0F) << 8
    hz = clk * 1000 / ((h + hb) * (v + vb))
    return '%dx%d @ %.2f Hz (pixel clock %.2f MHz)' % (h, v, hz, clk / 1000)

k = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, KEY)
blocks = {}
i = 0
while True:
    try:
        name, val, typ = winreg.EnumValue(k, i)
    except OSError:
        break
    blocks[name] = val
    i += 1
print('values:', ', '.join('%s(%s)' % (n, len(v) if isinstance(v, bytes) else v) for n, v in blocks.items()))
b0 = blocks.get('0')
if b0:
    for n, o in enumerate((54, 72, 90, 108)):
        if b0[o] or b0[o + 1]:
            print('base DTD %d%s: %s' % (n, ' (PREFERRED)' if n == 0 else '', dtd(b0, o)))
for name in ('1', '2', '3'):
    b = blocks.get(name)
    if not b or b[0] != 0x02:
        continue
    d = b[2]
    p = 4
    while p < d:
        tag, ln = b[p] >> 5, b[p] & 0x1F
        body = b[p + 1:p + 1 + ln]
        if tag == 2:
            vics = [x & 0x7F if x & 0x7F <= 64 else x for x in body]
            k4 = [VIC_4K[v] for v in vics if v in VIC_4K]
            print('block %s video data: VICs %s | 4K: %s' % (name, vics, k4))
        elif tag == 3 and len(body) >= 3:
            oui = body[0] | body[1] << 8 | body[2] << 16
            if oui == 0xC45DD8 and len(body) >= 7:
                print('block %s HDMI Forum VSDB: Max_FRL_Rate = %s (byte %#04x)' % (name, FRL.get(body[6] >> 4, body[6] >> 4), body[6]))
            else:
                print('block %s vendor block OUI %06X len %d' % (name, oui, ln))
        elif tag == 7 and body:
            print('block %s extended tag %d len %d' % (name, body[0], ln))
        p += 1 + ln
    o = d
    while o + 18 <= 127 and (b[o] or b[o + 1]):
        print('block %s DTD: %s' % (name, dtd(b, o)))
        o += 18
for n in ('CRU_Name', 'CRU_Range_Limits', 'CRU_Extensions'):
    if n in blocks:
        print(n, '=', blocks[n])
