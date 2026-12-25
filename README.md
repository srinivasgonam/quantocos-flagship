# Quantocos flagship site

A fast static website: 58 pages, no framework, no third-party scripts.

- `public/` is the finished site. Upload it to any static host.
- `_src/` holds the Python build that writes it.

```
pip install pillow
python -X utf8 _src/build.py                      # rebuild public/
python -m http.server 4173 --directory public     # preview at http://localhost:4173
python -X utf8 _src/pages.py /repo-name site      # copy for hosting in a sub-folder (GitHub Pages)
```

Email addresses, the form address, legal text, news and job listings are placeholders until launch.
