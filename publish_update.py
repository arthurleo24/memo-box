#!/usr/bin/env python3
"""生成绿色版自更新清单 latest.json（含 SHA-256）。

用法：
  GitHub: python publish_update.py --github OWNER/memo-box "更新说明"
  自建:   python publish_update.py https://cdn.example.com/memu "更新说明"

会读取 tauri.conf.json 的版本号、复制绿色 exe 为 MemoBox_<版本>_portable.exe 并写 latest.json。
发布时把 MemoBox_<版本>_portable.exe 和 latest.json 上传到 Release / COS 的 memo 目录。
"""
import json, sys, os, hashlib, shutil, datetime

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
src = os.path.join('src-tauri', 'target', 'release', 'memo-box.exe')
if not os.path.exists(src):
    raise SystemExit('找不到 src-tauri/target/release/memo-box.exe，请先构建')
asset = f'MemoBox_{ver}_portable.exe'
shutil.copyfile(src, asset)
data = open(asset, 'rb').read()
sha = hashlib.sha256(data).hexdigest()
latest = {
    'version': ver,
    'notes': note or cfg.get('bundle', {}).get('shortDescription', ''),
    'pub_date': datetime.datetime.now().astimezone().replace(microsecond=0).isoformat(),
    'platforms': {
        'windows-x86_64': {
            'url': base + '/' + asset,
            'sha256': sha,
            'size': len(data),
        }
    },
}
json.dump(latest, open('latest.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print('生成 latest.json：版本', ver)
print('绿色版文件', asset, f'({len(data)/1024/1024:.2f} MB)', 'sha256', sha[:16] + '...')
print('下载地址', base + '/' + asset)
