import re,glob,os
t=open('story.md').read();s=t[t.index('## One page'):t.index('## The clock of the story')]
for f in glob.glob('blind/*.txt'): os.remove(f)
p=re.findall(r'^(\d+)\. \*\*\d.*?\*\* (.*)$',s,re.M)
for n,b in p: open(f'blind/{n}.txt','w').write(b.replace(' (He says it so that you stay and ask. It works.)','')+'\n')
print(len(p),'parts',len(' '.join(b for _,b in p).split()),'words')
