"""Verify the rendered site after running `quarto render site`."""
from pathlib import Path
import json,sys,urllib.parse,html.parser,re
ROOT=Path(__file__).resolve().parent.parent
OUT=ROOT/'site/_site'
errors=[]
def resolve(url,base='/'):
    u=urllib.parse.urlparse(urllib.parse.urljoin('https://jameskrice7.github.io'+base,url))
    if u.netloc!='jameskrice7.github.io':return None
    path=OUT/urllib.parse.unquote(u.path).lstrip('/')
    if path.is_dir():path=path/'index.html'
    return path
live=json.loads((ROOT/'migration/live-urls.json').read_text())
for url in set(live):
    if not resolve(url).is_file():errors.append('Missing live URL: '+url)
assets=json.loads((ROOT/'migration/live-assets.json').read_text(encoding='utf-8'))
for name in assets:
    if not (OUT/name).is_file():
        errors.append('Missing published asset: '+name)
content=json.loads((ROOT/'migration/content-map.json').read_text(encoding='utf-8'))
for item in content:
    p=resolve(item['url'])
    if not p.is_file():errors.append('Content page missing: '+item['source'])
class Links(html.parser.HTMLParser):
    def __init__(self):super().__init__();self.urls=[]
    def handle_starttag(self,tag,attrs):
        for k,v in attrs:
            if (tag in ['a','link'] and k=='href') or (tag in ['img','script','iframe'] and k=='src'):
                if v:self.urls.append(v)
broken=[]
weekly_cards=0
for p in OUT.rglob('*.html'):
    if any(x in p.relative_to(OUT).parts for x in ['site_libs','assets','talkmap']):continue
    parser=Links();parser.feed(p.read_text(encoding='utf-8'))
    for path,body in re.findall(r'<div class="week" data-slide-path="([^"]+)">(.*?)</div>',p.read_text(encoding='utf-8'),re.S):
        weekly_cards+=1
        exists=resolve(path).is_file()
        if exists != ('Download slides' in body):errors.append('Incorrect seminar availability: '+path)
    base='/'+p.relative_to(OUT).as_posix()
    for url in parser.urls:
        if url.startswith(('#','mailto:','tel:','data:','javascript:')):continue
        dest=resolve(url,base)
        if dest is not None and not dest.is_file():broken.append({'page':base,'target':url})
# Legacy template demonstration pages can contain example links; record separately.
legacy=['/markdown/','/archive-layout-with-content/','/portfolio/','/posts/','/terms/','/markdown_generator/']
preexisting=[b for b in broken if any(b['page'].startswith(p) for p in legacy)]
actionable=[b for b in broken if b not in preexisting]
errors.extend('Broken link: '+str(b) for b in actionable)
report={'live_urls_verified':len(set(live)),'static_assets_verified':len(assets),'content_pages_verified':len(content),'weekly_seminar_slots_verified':weekly_cards,'legacy_example_link_issues':preexisting,'errors':errors}
(ROOT/'migration/verification.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
print(json.dumps(report,indent=2))
sys.exit(bool(errors))
