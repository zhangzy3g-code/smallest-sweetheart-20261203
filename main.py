import json,os,re
q="happy yay sad sorry tired rest anxious breathe angry vent excited woohoo lonely company bored game".split()
w=lambda s:re.findall(r"\w+",s)
n=lambda s:[x for x in w(s)if x!="I" and x[0].isupper()]
f=os.listdir("/input")[0]
a,o,h,g=json.load(open("/input/"+f)).values()
u=[x[6:]for x in h if x[4]==":"]
p=[x[11:]for x in h if x[4]!=":"]
s={y.lower() for y in w(g)if len(y)>2}
b=[x for x in u if{y.lower() for y in w(x)if len(y)>2}&s]
r=list(dict.fromkeys(y for x in b for y in n(x)))
e=q[q.index(o)+1]
t=(a+", "+e+" "+" ".join(r)).strip()
v=p and w(p[-1].lower())or[]
if w(t.lower())==v:t+=" once more"
R=[]
for y in n(g):
 if R and len(R[-1])+len(y)<100:R[-1]+=" "+y
 else:R.append(y)
open("/output/"+f[:-3]+".out","w").write(json.dumps({"reply":t,"remember":R})+"\n")
