"""사진첩 추가 도우미: python3 -I tools/addalb.py "월-일-제목앞6" 폴더명 ts1 ts2 ...  (/tmp 내 내려받은 사진 → beta/2025/img/g/폴더명)"""
import sys, glob, json, os
from PIL import Image
key, name, *tss = sys.argv[1:]
D = '/tmp/claude-tool-results/e88ce919-998b-53e0-9726-d567ee5d6c0d/'
out = f'/home/user/ilmack/beta/2025/img/g/{name}'
os.makedirs(out, exist_ok=True)
fs = []
for i, ts in enumerate(tss, 1):
    f = glob.glob(D + '*blob-' + ts + '-*')[0]
    im = Image.open(f).convert('RGB'); im.thumbnail((1100, 1100))
    im.save(f'{out}/{i}.jpg', quality=80); fs.append(f'g/{name}/{i}.jpg')
p = '/home/user/ilmack/tools/album-2025.json'
a = json.load(open(p, encoding='utf-8')); a[key] = fs
json.dump(a, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
