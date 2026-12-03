"""Run locally with Python 3 and internet access, before deploying."""
import pathlib, urllib.request, zipfile, io, shutil
root=pathlib.Path(__file__).resolve().parents[1]
url='https://codeload.github.com/zegoul/Fading-colors-Color-theory-game/zip/refs/heads/main'
with urllib.request.urlopen(url,timeout=120) as response: data=response.read()
with zipfile.ZipFile(io.BytesIO(data)) as archive:
    for item in archive.infolist():
        parts=pathlib.PurePosixPath(item.filename).parts[1:]
        if not parts or '..' in parts or item.is_dir(): continue
        if parts[0] not in ('assets','css','data','game art','js','sounds','index.html'): continue
        dest=root/'game'/pathlib.Path(*parts)
        dest.parent.mkdir(parents=True,exist_ok=True)
        with archive.open(item) as src, dest.open('wb') as out: shutil.copyfileobj(src,out)
print('Game installed. Test game/index.html through a local HTTP server.')
p=root/'game/index.html'
s=p.read_text(encoding='utf-8')
guard="""<script>(function(){var u=navigator.userAgent;if(/Android|iPhone|iPad|iPod|Mobile/i.test(u)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1)||!/Chrome\\//.test(u)||/Edg\\/|OPR\\/|SamsungBrowser|CriOS/.test(u)){location.replace('../game-unavailable.html');}})();</script>"""
import re
s=re.sub(r'(<head[^>]*>)',lambda m:m.group(1)+guard,s,count=1,flags=re.I)
p.write_text(s,encoding='utf-8')
