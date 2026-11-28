import os,re,random
L='lines'; ids={f[:-3] for f in os.listdir(L) if f.endswith('.md') and f!='README.md'}
pat=re.compile(r"(?:\]\((?:\.\./lines/|\./)?|lines/)([a-z0-9-]+)\.md|`([a-z0-9-]+)`")
pairs={}
for i in sorted(ids):
    if i=='tired-of-trees': continue
    for ln in open(f'{L}/{i}.md',encoding='utf-8'):
        for m in pat.finditer(ln):
            b=m.group(1) or m.group(2)
            if b in ids and b!=i and b!='tired-of-trees':
                key=tuple(sorted((i,b)))
                pairs.setdefault(key,(i,b,ln.strip()))
print(len(pairs),'undirected edges excluding tired-of-trees')
random.seed(20261128)
for k in random.sample(sorted(pairs),20):
    a,b,ln=pairs[k]
    j=ln.find(b); print(f'\n## {a} -> {b}\n', ln[max(0,j-260):j+200])
