#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成绿色版自更新清单 latest.json（含 SHA-256），并复制 portable exe。

用法：
  python publish_update.py [base_url] [更新说明|auto] [--max-lines N]
  python publish_update.py --github OWNER/memo-box [更新说明|auto] [--max-lines N]

规则：
- base_url 省略时默认腾讯云 COS 地址；--github 模式用 GitHub Releases latest/download。
- 更新说明省略或传 auto 时，自动从 CHANGELOG.md 当前版本「### 中文」提取 bullet 的加粗标题，
  生成「• 标题」逐条一行的多行公告（建议 CHANGELOG 标题控制在 6~16 个字符，简洁易读）。
- --max-lines 指定公告最大条数，默认 6（新版弹窗 .up-notes 为 108px 可滚动左对齐区）。
  当线上仍存在 max-height:80px 的旧版客户端弹窗时，发布时建议显式传 --max-lines 4。
"""
import datetime
import hashlib
import json
import os
import re
import shutil
import sys

DEFAULT_BASE = 'https://memobox-0224-1363372533.cos.ap-shanghai.myqcloud.com/memo'


def extract_notes_from_changelog(ver, max_lines=6):
    text = open('CHANGELOG.md', encoding='utf-8').read()
    m = re.search(r'^##\s+v?' + re.escape(ver) + r'(?=[\s—-])[^\n]*\r?\n(.*?)(?=\r?\n##\s|\Z)',
                  text, re.S | re.M)
    if not m:
        return ''
    block = m.group(1)
    cm = re.search(r'^###\s+中文\s*\r?\n(.*?)(?=\r?\n###|\Z)', block, re.S | re.M)
    section = cm.group(1) if cm else block
    titles = []
    for line in section.splitlines():
        tm = re.match(r'^\s*-\s+\*\*(.+?)\*\*', line)
        if tm and tm.group(1).strip():
            titles.append(tm.group(1).strip())
    titles = titles[:max_lines]
    return '\n'.join('• ' + t for t in titles)


def extract_body_from_changelog(ver):
    text = open('CHANGELOG.md', encoding='utf-8').read()
    m = re.search(r'^(##\s+v?' + re.escape(ver) + r'(?=[\s—-])[^\n]*\r?\n.*?)(?=\r?\n##\s|\Z)',
                  text, re.S | re.M)
    return m.group(1).strip() if m else ''


def main():
    args = sys.argv[1:]
    max_lines = 6
    if '--max-lines' in args:
        i = args.index('--max-lines')
        if i + 1 >= len(args):
            raise SystemExit('--max-lines 需要跟一个正整数')
        try:
            max_lines = max(1, int(args[i + 1]))
        except ValueError:
            raise SystemExit('--max-lines 需要跟一个正整数')
        del args[i:i + 2]

    if args and args[0] == '--github':
        if len(args) < 2:
            raise SystemExit('用法: python publish_update.py --github OWNER/repo [更新说明|auto]')
        repo = args[1].strip('/')
        base = f'https://github.com/{repo}/releases/latest/download'
        note = args[2] if len(args) > 2 else 'auto'
    else:
        base = DEFAULT_BASE
        note = 'auto'
        if args:
            if args[0] != 'auto':
                base = args[0].rstrip('/')
                note = args[1] if len(args) > 1 else 'auto'
            else:
                note = 'auto'

    cfg = json.load(open('src-tauri/tauri.conf.json', encoding='utf-8'))
    ver = cfg['version']
    if note.strip() == '' or note.strip().lower() == 'auto':
        note = extract_notes_from_changelog(ver, max_lines)
        if note:
            print('已从 CHANGELOG.md 自动提取公告（%d 行）：\n%s' % (len(note.splitlines()), note))
        else:
            print('警告：未从 CHANGELOG.md 提取到公告，回退到 shortDescription')
    note = note or cfg.get('bundle', {}).get('shortDescription', '')

    src = os.path.join('src-tauri', 'target', 'release', 'memo-box.exe')
    if not os.path.exists(src):
        raise SystemExit('找不到 src-tauri/target/release/memo-box.exe，请先构建')
    asset = f'MemoBox_{ver}_portable.exe'
    shutil.copyfile(src, asset)
    data = open(asset, 'rb').read()
    sha = hashlib.sha256(data).hexdigest()
    latest = {
        'version': ver,
        'notes': note,
        'pub_date': datetime.datetime.now().astimezone().replace(microsecond=0).isoformat(),
        'platforms': {
            'windows-x86_64': {
                'url': base + '/' + asset,
                'sha256': sha,
                'size': len(data),
            }
        },
    }
    with open('latest.json', 'w', encoding='utf-8') as f:
        json.dump(latest, f, ensure_ascii=False, indent=2)
    # Also write full Markdown release notes body for CI / GitHub Release use
    body = extract_body_from_changelog(ver)
    if body:
        with open('release_body.md', 'w', encoding='utf-8') as f:
            f.write(body + '\n')
    print('生成 latest.json：版本', ver)
    print('绿色版文件', asset, f'({len(data)/1024/1024:.2f} MB)', 'sha256', sha[:16] + '...')
    print('下载地址', base + '/' + asset)


if __name__ == '__main__':
    main()
