import json,os,re
d=json.load(open('/input/'+(f:=os.listdir('/input')[0])))
W=lambda s:re.findall(r'\w+',s)
N=lambda s:[w for w in W(s)if w!='I'and w[0].isupper()]
V=lambda s:{w.lower()for w in W(s)if len(w)>2}
n,m,h,g=d.values()
v=V(g)
R=[]
for x in h:
 if x[0]=='u':
  l=x[6:]
  if v&V(l):R+=[w for w in N(l)if w not in R]
A='happy yay sad hug tired nap anxious calm angry vent excited hype lonely alone bored game'.split()
w=A[A.index(m)+1]
r=f'oh {n}, {w}! i remember {' '.join(R)}. truly.'
q=N(g)
json.dump({'reply':r,'remember':[' '.join(q)]if q else[]},open('/output/'+f[:-3]+'.out','w'))
