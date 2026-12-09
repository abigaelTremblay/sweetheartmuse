"""Rebuild VersusFixedAI_P.pak from the installed SoulCalibur VI. See REBUILD.txt.
Usage: python rebuild.py [game_dir] [out_pak]
Requires: pip install pycryptodome
"""
import hashlib, io, json, re, struct, sys, time, zlib, os
from Crypto.Cipher import AES

GAME = sys.argv[1] if len(sys.argv) > 1 else r'C:\Program Files (x86)\Steam\steamapps\common\SoulcaliburVI'
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'VersusFixedAI_P.pak')
ROOT = os.path.join(GAME, 'SoulcaliburVI')
PAKS = os.path.join(ROOT, 'Content', 'Paks')
KNOWN_KEY = '51794e5444284273614e6c675f297132754f3936626c667a25744e4379232e67'  # ASCII "QyNTD(BsaNlg_)q2uO96blfz%tNCy#.g"
TARGET = 'UI/GameFlow/GameScenes/BattleSetup/VersusBattleSetupScene'

# Vanilla RandomIntegerInRange(min,max) literal pairs -> replacement (min,max).
# Rank ranges (Normal, Hard, VeryHard, Legendary) and waza ranges (Hard, VeryHard, Legendary).
# Rank and waza share ranges 1-2..3-5 only partly, so they are told apart by order: 4 rank calls, then 3 waza calls.
RANK = {(1, 2): (2, 2), (2, 3): (3, 3), (3, 4): (4, 4), (4, 5): (6, 6)}
WAZA = {(1, 3): (3, 3), (2, 4): (4, 4), (3, 5): (5, 5)}
PAIR = re.compile(rb'\x1d(....)\x1d(....)\x16', re.S)  # EX_IntConst min, EX_IntConst max, EX_EndFunctionParms


def footer(path):
    with open(path, 'rb') as f:
        f.seek(-45, 2)
        enc, magic, ver, off, size = struct.unpack('<BIIQQ', f.read(25))
    assert magic == 0x5A6F12E1, f'not a pak: {path}'
    return enc, ver, off, size


def find_key(pak):
    _, _, off, _ = footer(pak)
    with open(pak, 'rb') as f:
        f.seek(off); blk = f.read(16)
    ok = lambda k: AES.new(k, AES.MODE_ECB).decrypt(blk)[4:9] == b'../..'
    if ok(bytes.fromhex(KNOWN_KEY)):
        return bytes.fromhex(KNOWN_KEY)
    print('Known key failed; scanning the exe (about 2 minutes)...')
    exe = open(os.path.join(ROOT, 'Binaries', 'Win64', 'SoulcaliburVI.exe'), 'rb').read()
    for o in range(0, len(exe) - 32, 4):
        k = exe[o:o + 32]
        if len(set(k)) >= 20 and ok(k):
            print('New key:', k.hex()); return k
    sys.exit('AES key not found. Search the web for the current SoulCalibur VI AES key.')


def fstr(b):
    n = struct.unpack('<i', b.read(4))[0]
    return b.read(-n * 2)[:-2].decode('utf-16') if n < 0 else b.read(n)[:-1].decode('latin1')


def extract(paths, key):
    aes = AES.new(key, AES.MODE_ECB); pad = lambda n: n + (-n) % 16; found = {}
    for name in sorted(os.listdir(PAKS)):
        p = os.path.join(PAKS, name)
        if not name.endswith('.pak') or not os.path.isfile(p): continue
        enc, ver, off, size = footer(p)
        with open(p, 'rb') as f:
            f.seek(off); raw = f.read(size)
            if enc: raw = aes.decrypt(raw + b'\0' * ((-len(raw)) % 16))
            b = io.BytesIO(raw); mount = fstr(b)
            for _ in range(struct.unpack('<i', b.read(4))[0]):
                fn = fstr(b); o, s, us, cm = struct.unpack('<QQQI', b.read(28)); b.read(20)
                blocks = [struct.unpack('<QQ', b.read(16)) for _ in range(struct.unpack('<I', b.read(4))[0])] if cm else []
                e, _ = struct.unpack('<BI', b.read(5))
                full = (mount + fn).replace('../../../SoulcaliburVI/Content/', '')
                if full not in paths: continue
                data = b''
                for s0, s1 in (blocks or [(o + 53, o + 53 + s)]):
                    f.seek(s0); chunk = f.read(pad(s1 - s0) if e else s1 - s0)
                    if e: chunk = aes.decrypt(chunk)
                    chunk = chunk[:s1 - s0]
                    data += zlib.decompress(chunk) if cm else chunk
                found[full] = data
    missing = set(paths) - set(found)
    if missing: sys.exit(f'Not found in game paks: {missing}')
    return found


def patch(uexp):
    u = bytearray(uexp); hits = []
    for m in PAIR.finditer(u):
        pair = struct.unpack('<ii', m.group(1) + m.group(2))
        if pair in RANK or pair in WAZA: hits.append((m.start(), pair))
    print('Found ranges:', [p for _, p in hits])
    pairs = [p for _, p in hits]
    if pairs != list(RANK) + list(WAZA):
        sys.exit('Ranges differ from the 2026 layout; the update changed the Versus logic. Patch manually (see REBUILD.txt).')
    for i, (o, pair) in enumerate(hits):
        new = (RANK if i < 4 else WAZA)[pair]
        struct.pack_into('<i', u, o + 1, new[0]); struct.pack_into('<i', u, o + 6, new[1])
    return bytes(u)


def write_pak(files, out):
    s = lambda x: struct.pack('<i', len(x.encode()) + 1) + x.encode() + b'\0'
    ent = lambda off, d: struct.pack('<QQQI', off, len(d), len(d), 0) + hashlib.sha1(d).digest() + struct.pack('<BI', 0, 0)
    body = idx = b''
    for name, d in files:
        off = len(body); body += ent(0, d) + d; idx += s(name) + ent(off, d)
    index = s('../../../SoulcaliburVI/Content/') + struct.pack('<i', len(files)) + idx
    foot = struct.pack('<BIIQQ', 0, 0x5A6F12E1, 4, len(body), len(index)) + hashlib.sha1(index).digest()
    open(out, 'wb').write(body + index + foot)


if __name__ == '__main__':
    t = time.time()
    key = find_key(os.path.join(PAKS, 'pakchunk0-WindowsNoEditor.pak'))
    names = [TARGET + '.uasset', TARGET + '.uexp']
    data = extract(names, key)
    write_pak([(names[0], data[names[0]]), (names[1], patch(data[names[1]]))], OUT)
    print(f'Wrote {OUT} in {time.time() - t:.0f}s. Copy it to {PAKS}\\~mods\\')
