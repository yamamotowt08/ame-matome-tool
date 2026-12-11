"""src/10分雨量まとめツール.html の部品（cdnjs から読むもの）を vendor/ の中身に置き換えて、
dist/10分雨量まとめツール.html（ネットにつながなくても動く 1 つの HTML）を作る。

    python3 build.py
"""
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
NAME = '10分雨量まとめツール.html'
CDN = 'https://cdnjs.cloudflare.com/ajax/libs'


def vendor(name):
    # </script> がそのまま入っていると HTML が途中で切れるので逃がす
    return (HERE / 'vendor' / name).read_text(encoding='utf-8').replace('</script', '<\\/script')


def replace_once(html, old, new):
    if html.count(old) != 1:
        raise SystemExit(f'置き換える所が見つからない: {old[:80]}')
    return html.replace(old, new)


html = (HERE / 'src' / NAME).read_text(encoding='utf-8')
html = replace_once(html, f'<script src="{CDN}/xlsx/0.18.5/xlsx.full.min.js"></script>',
                    '<script>\n' + vendor('xlsx.full.min.js') + '\n</script>')
html = replace_once(html, f'<script src="{CDN}/jszip/3.10.1/jszip.min.js"></script>',
                    '<script>\n' + vendor('jszip.min.js') + '\n</script>')

out = HERE / 'dist' / NAME
out.parent.mkdir(exist_ok=True)
out.write_text(html, encoding='utf-8')
print(f'{out}  {out.stat().st_size / 1024:.0f} KB')

# 公開ページ（GitHub Pages は保管箱のいちばん上の index.html を出す）と、
# リリースに付ける英数字名のファイル（リリースは日本語のファイル名が使えない）
for extra in (HERE / 'index.html', HERE / 'dist' / 'ame-matome-tool.html'):
    extra.write_text(html, encoding='utf-8')
    print(extra)
