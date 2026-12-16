#!/usr/bin/env python3
"""生成 latest.json 更新清单。

用法：
  GitHub: python publish_update.py --github OWNER/memo-box "更新说明"
  自建:   python publish_update.py https://cdn.example.com/memu "更新说明"
"""
import json, glob, sys, os, datetime

args = sys.argv[1:]
if args and args[0] == '--github':
    if len(args) < 2:
        raise SystemExit('用法: python publish_update.py --github OWNER/repo "更新说明"')
    repo = args[1].strip('/')
    base = f'https://github.com/{repo}/releases/latest/download'
    note = args[2] if len(args) > 2 else ''
else:
    base = (args[0] if args else 'https://你的域名或CDN/memu').rstrip('/')
    note = args[1] if len(args) > 1 else ''

cfg = json.load(open('src-tauri/tauri.conf.json', encoding='utf-8'))
ver = cfg['version']
sig_files = sorted(glob.glob('src-tauri/target/release/bundle/nsis/*.sig'), key=os.path.getmtime)
if not sig_files:
    raise SystemExit('没有找到 .sig 签名文件，请先带私钥构建')
sig_file = sig_files[-1]
sig = open(sig_file, encoding='utf-8').read().strip()
exe = os.path.basename(sig_file)[:-4]
latest = {
    'version': ver,
    'notes': note or cfg.get('bundle', {}).get('shortDescription', ''),
    'pub_date': datetime.datetime.now().astimezone().replace(microsecond=0).isoformat(),
    'platforms': {'windows-x86_64': {'signature': sig, 'url': base + '/' + exe}},
}
json.dump(latest, open('latest.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('生成 latest.json：版本', ver)
print('下载地址', base + '/' + exe)
