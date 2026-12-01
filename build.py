# Monta o resource pack do servidor a partir da pasta pack/ e mostra o SHA-1 que vai no server.properties.
# uso:
#   python build.py                 -> gera dist/CobbleOmega-ResourcePack.zip e mostra o sha1
#   python build.py --servidor URL  -> também troca link e sha1 no proxy (plugin CobblePack do Velocity, com backup)
import hashlib, os, sys, zipfile, shutil, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'pack')
OUT = os.path.join(HERE, 'dist', 'CobbleOmega-ResourcePack.zip')
PROXY = r'C:\Users\grimm\OneDrive\Desktop\CobbleOmega-Velocity-Test\plugins\cobblepack\config.properties'
FIXED = (2026, 1, 1, 0, 0, 0)  # data fixa: o mesmo conteúdo sempre dá o mesmo hash

os.makedirs(os.path.dirname(OUT), exist_ok=True)
files = []
for dp, dn, fn in os.walk(SRC):
    dn.sort()
    for f in sorted(fn):
        files.append(os.path.join(dp, f))
tmp = OUT + '.tmp'
with zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED, compresslevel=6) as z:
    for p in files:
        rel = os.path.relpath(p, SRC).replace(os.sep, '/')
        info = zipfile.ZipInfo(rel, FIXED)
        info.compress_type = zipfile.ZIP_STORED if rel.endswith(('.ogg', '.png')) else zipfile.ZIP_DEFLATED
        info.external_attr = 0o644 << 16
        z.writestr(info, open(p, 'rb').read())
with zipfile.ZipFile(tmp) as z:
    assert z.testzip() is None
    assert 'pack.mcmeta' in z.namelist()
os.replace(tmp, OUT)
sha1 = hashlib.sha1(open(OUT, 'rb').read()).hexdigest()
print('pacote:', OUT)
print('tamanho:', round(os.path.getsize(OUT) / 1e6, 1), 'MB,', len(files), 'arquivos')
print('sha1:', sha1)

if '--servidor' in sys.argv:
    # A pack é mandada pelo proxy (plugin CobblePack no Velocity), na entrada da rede. A config é relida a cada
    # entrada, então não precisa reiniciar nada.
    url = sys.argv[sys.argv.index('--servidor') + 1]
    shutil.copy(PROXY, PROXY + '.bak-pack-' + datetime.datetime.now().strftime('%Y%m%d-%H%M%S'))
    out = []
    for l in open(PROXY, encoding='utf-8').read().splitlines():
        if l.startswith('url='):
            l = 'url=' + url
        elif l.startswith('sha1='):
            l = 'sha1=' + sha1
        out.append(l)
    open(PROXY, 'w', encoding='utf-8', newline='\n').write('\n'.join(out) + '\n')
    print('proxy atualizado (CobblePack, backup feito). Vale para quem entrar a partir de agora.')
