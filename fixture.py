import sys,random,resource
resource.setrlimit(resource.RLIMIT_CPU,(3,3))
resource.setrlimit(resource.RLIMIT_AS,(192*1024*1024,)*2)
resource.setrlimit(resource.RLIMIT_FSIZE,(0,0))
resource.setrlimit(resource.RLIMIT_NPROC,(0,0))
random.seed(125)
def events():
 for i in range(100):
  e=[(random.choice(['nas',' NAS','Desktop ','Router',' ','dEsKTOp']),random.randint(6,12),random.choice(['up','down','timeout','UP'])) for _ in range(random.randint(0,20))]
  ttl=i%4;byhost={}
  for name,t,s in e:
   name=name.strip().lower()
   if name and t<=10 and (name not in byhost or t>=byhost[name][0]):byhost[name]=t,s
  yield (e,10,ttl),{name:s if 10-t<=ttl and s in ('up','down') else 'unknown' for name,(t,s) in sorted(byhost.items())}
def logs():
 for i in range(100):
  lines=['z'*random.randint(0,10) for _ in range(random.randint(0,24))]
  limit=i%16+1;chunks=[]
  for line in lines:
   if not chunks or sum(len(x)+1 for x in chunks[-1])+len(line)+1>limit:chunks.append([])
   chunks[-1].append(line)
  yield (lines,limit),chunks
index=int(sys.argv[1]);name=('summarize','split_logs')[index]
cases=list((events,logs)[index]())
ns={};exec(compile(sys.stdin.read(),'<answer>','exec'),ns)
passed=0
for a,expected in cases:
 inputs=(list(a[0]),*a[1:])
 result=ns[name](*inputs)
 passed+=inputs==a and result==expected and (index or list(result)==list(expected))
print(passed)
