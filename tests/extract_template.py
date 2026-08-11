#!/usr/bin/env python3
import sys
import re

if len(sys.argv) < 3:
    sys.exit(1)

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

pb_path = sys.argv[1]
key = sys.argv[2]

with open(pb_path, 'r', encoding='utf-8') as f:
    text = f.read()

if key == '6-pre':
    m = re.search(r'`scripts/hooks/pre-commit`[：:]\s*\n+```(?:sh|bash)?\n(.*?)```', text, re.DOTALL)
    if m:
        sys.stdout.write(m.group(1))
elif key == '6-msg':
    m = re.search(r'`scripts/hooks/commit-msg`[：:]\s*\n+```(?:sh|bash)?\n(.*?)```', text, re.DOTALL)
    if m:
        sys.stdout.write(m.group(1))
else:
    pattern = r'### 模板 ' + re.escape(key) + r'[:：][^\n]*\n.*?```(?:\w+)?\n(.*?)```'
    m = re.search(pattern, text, re.DOTALL)
    if m:
        sys.stdout.write(m.group(1))
