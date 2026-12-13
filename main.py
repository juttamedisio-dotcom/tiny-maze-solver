import os
from pathlib import Path
I=Path(os.getenv("MAKEFUN_INPUT_DIR")or"/input");O=Path(os.getenv("MAKEFUN_OUTPUT_DIR")or"/output")
O.mkdir(parents=True,exist_ok=True)
for f in I.glob("*.in"):
 it=iter(f.read_text(encoding="utf-8-sig").split());A=[]
 try:T=int(next(it))
 except:T=0
 for _ in range(max(T,0)):
  try:r,c=int(next(it)),int(next(it))
  except:A.append(-1);continue
  G="".join(x[:c].ljust(c,"#")for x in[next(it,"")for _ in range(max(r,0))])
  s=G.find("S");e=G.find("E")
  if s<0 or e<0:A.append(-1);continue
  v={s};q=[s];d=0
  while q and e not in v:
   d+=1;n=[]
   for x in q:
    z=x%c;w=[]
    if z:w.append(x-1)
    if z<c-1:w.append(x+1)
    if x>=c:w.append(x-c)
    if x<len(G)-c:w.append(x+c)
    for y in w:
     if y not in v and G[y]!="#":v.add(y);n.append(y)
   q=n
  A.append(d if e in v else-1)
 (O/(f.stem+".out")).write_text("".join(f"{a}\n"for a in A))
