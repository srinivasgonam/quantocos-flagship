"""Copy public/ for hosting under a sub-folder, such as GitHub Pages: python -X utf8 _src/pages.py /repo-name <output folder>"""
import os
import re
import shutil
import sys

base, out = sys.argv[1].rstrip('/'), sys.argv[2]
src = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'public')
# '/quantocos-flagship' may arrive as a Windows path from Git Bash
base = '/' + base.replace('\\', '/').rsplit('/', 1)[-1]
shutil.copytree(src, out, dirs_exist_ok=True)
for folder, _, files in os.walk(out):
    if '.git' in folder.split(os.sep):
        continue
    for name in files:
        path = os.path.join(folder, name)
        if not name.endswith(('.html', '.css', '.js', '.json')):
            continue
        with open(path, encoding='utf-8') as f:
            s = f.read()
        if name.endswith('.html'):
            s = re.sub(r'(\s(?:href|src|data-img|action|poster|data-url)=")/(?!/)', r'\1' + base + '/', s)
            s = re.sub(r'(\ssrcset=")([^"]*)', lambda m: m[1] + re.sub(r'(^|,\s*)/(?!/)', r'\1' + base + '/', m[2]), s)
        elif name.endswith('.css'):
            s = re.sub(r'url\(/(?!/)', 'url(' + base + '/', s)
        elif name.endswith('.js'):
            s = s.replace("fetch('/search.json'", f"fetch('{base}/search.json'")
        elif name == 'search.json':
            s = re.sub(r'("u":\s*")/', r'\1' + base + '/', s)
        with open(path, 'w', encoding='utf-8', newline='') as f:
            f.write(s)
open(os.path.join(out, '.nojekyll'), 'w').close()
