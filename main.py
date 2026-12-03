import json,os
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'calm','angry':'vent','excited':'hype','lonely':'alone','bored':'game'}
W=lambda s:''.join(c if c.isalnum() else ' ' for c in s).split()
i=os.listdir('/input')[0]
d=json.load(open('/input/'+i))
n,m,h=d['name'],d['message'],d['history']
S={x.lower() for x in W(m)if len(x)>2}
R=[]
for t in h:
 if t[:6]=='user: ':
  u=W(t[6:])
  if any(x.lower() in S for x in u if len(x)>2):R+=[x for x in u if x!='I'and x[0].isupper()and x not in R]
r=n+', '+M[d['mood']]+'! '
if R:r+='I remember '+' and '.join(R)+'. '
r+='Always here, always listening.'
s=' '.join(x for x in W(m)if x!='I'and x[0].isupper())
open('/output/'+i[:-3]+'.out','w').write(json.dumps({'reply':r,'remember':[s]if s else[]})+'\n')
