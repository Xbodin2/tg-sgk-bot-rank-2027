import os, re, subprocess, sys, time
rows=[l.split('\t') for l in open('/root/sgk2027/bots.tsv').read().strip().split('\n')]
os.makedirs('/root/sgk2027/avatars', exist_ok=True)
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36"
ok=0; no=[]
for bid, un in rows:
    dst=f"/root/sgk2027/avatars/{bid}.jpg"
    if os.path.exists(dst) and os.path.getsize(dst)>2000:
        ok+=1; continue
    html=subprocess.run(["curl","-sL","-m","20","-A",UA,f"https://t.me/{un}"],capture_output=True).stdout.decode('utf-8','ignore')
    m=re.search(r'og:image"\s+content="([^"]+)"', html)
    if not m: no.append(bid); continue
    subprocess.run(["curl","-sL","-m","25","-A",UA,m.group(1),"-o",dst])
    if os.path.exists(dst) and os.path.getsize(dst)>2000: ok+=1
    else:
        if os.path.exists(dst): os.remove(dst)
        no.append(bid)
print("avatars_ok", ok, "missing", len(no), no[:10])
