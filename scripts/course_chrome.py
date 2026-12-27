"""Opt-in shell for real course readers; never publish this on source-only/redirect pages."""
import json, re
from pathlib import Path
TAG='<script defer src="../../assets/course-chrome.js?v=1"></script>'
B10={'electrodynamics','solid-state-physics','embedded-systems','middle-eastern-religions','information-optics'}
def eligible(slug,src,known):
    return slug not in B10 and (known or slug in {'dsp','sensors','xigai'}) and '</head>' in src and not re.search(r'http-equiv=["\']refresh|location\.replace\(',src[:1000],re.I)
def inject(slug,src,known):
    if TAG in src or not eligible(slug,src,known):return src
    return src.replace('</head>',TAG+'</head>',1)
def apply(root):
    cat=json.loads((root/'catalog.js').read_text().split('=',1)[1].rstrip(' ;\n'));n=0;listing={}
    for c in cat['courses']:
        slug=c['id']
        if c['kind']!='course' or slug in B10:continue
        paths=[]
        for f in sorted((root/'courses'/slug).glob('*.html')):
            src=f.read_text()
            out=inject(slug,src,True)
            if out!=src:f.write_text(out);n+=1
            if TAG in out:paths.append(f.name)
        if paths:listing[slug]=paths
    return n,listing
if __name__=='__main__':
    n,rows=apply(Path(__file__).resolve().parents[1]);print(f'{n} updated; {len(rows)} courses, {sum(map(len,rows.values()))} reader pages')
