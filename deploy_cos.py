#!/usr/bin/env python3
"""把当前版本的绿色 exe 与 latest.json 上传到腾讯云 COS（配置来自 ~/.memo_box/cos.json）。

用法：python deploy_cos.py
配置（不在仓库内）：
  {"secret_id":"...","secret_key":"...","bucket":"...","region":"ap-shanghai","prefix":"memo","base_url":"https://..."}
"""
import os, json, hashlib, urllib.request

cfg_path = os.path.expanduser('~/.memo_box/cos.json')
if not os.path.exists(cfg_path):
    raise SystemExit('缺少 ~/.memo_box/cos.json')
cfg = json.load(open(cfg_path, encoding='utf-8'))

from qcloud_cos import CosConfig, CosS3Client
conf = CosConfig(Region=cfg['region'], SecretId=cfg['secret_id'], SecretKey=cfg['secret_key'], Scheme='https')
client = CosS3Client(conf)

root = os.path.dirname(os.path.abspath(__file__))
latest_path = os.path.join(root, 'latest.json')
latest = json.load(open(latest_path, encoding='utf-8'))
ver = latest['version']
exe_name = f'MemoBox_{ver}_portable.exe'
exe_path = os.path.join(root, exe_name)
if not os.path.exists(exe_path):
    raise SystemExit(f'找不到 {exe_name}，请先构建并运行 publish_update.py')
exe_data = open(exe_path, 'rb').read()
sha = hashlib.sha256(exe_data).hexdigest()
expected_sha = latest['platforms']['windows-x86_64'].get('sha256', '')
if expected_sha and expected_sha != sha:
    raise SystemExit('latest.json 的 sha256 与 exe 不一致，请重新运行 publish_update.py')
prefix = cfg.get('prefix', 'memo').strip('/')
exe_key = f'{prefix}/{exe_name}'
latest_key = f'{prefix}/latest.json'
base = cfg['base_url'].rstrip('/')

# 上传 exe
client.put_object(Bucket=cfg['bucket'], Key=exe_key, Body=exe_data,
                  ContentType='application/x-msdownload')
print('上传 exe:', exe_key, f'{len(exe_data)/1024/1024:.2f} MB', 'sha256', sha[:16])
# 上传 latest.json（禁止缓存，保证旧客户端立刻看到新版本）
client.put_object(Bucket=cfg['bucket'], Key=latest_key, Body=json.dumps(latest, ensure_ascii=False, indent=2).encode('utf-8'),
                  ContentType='application/json; charset=utf-8', CacheControl='no-cache, no-store, max-age=0')
print('上传清单:', latest_key, 'version', ver)

# 公网验证
def fetch(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'MemoBox-Deploy', 'Cache-Control': 'no-cache'})
    with urllib.request.urlopen(req, timeout=40) as r:
        return r.status, r.read()

st, lb = fetch(f'{base}/{latest_key}?t={sha[:8]}')
rj = json.loads(lb.decode('utf-8'))
p = rj['platforms']['windows-x86_64']
print('公网 latest.json:', st, 'version', rj['version'], 'url', p['url'])
st2, eb = fetch(p['url'])
h = hashlib.sha256(eb).hexdigest()
ok = (st2 == 200 and len(eb) == len(exe_data) and h == sha)
print('公网 exe:', st2, len(eb), 'sha256', h[:16], 'MATCH', ok)
if not ok:
    raise SystemExit('公网校验失败')
print('COS 发布完成')
