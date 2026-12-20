#!/usr/bin/env python3
"""Check of the Chapter 2 route-time loader on random graphs (not on dm6 data).

Reimplements Calc_G_time_2 / Calc_G_time_2_apply from workflow/code/0.12c/src/marker.qc:
20 loader entities, up to 40 markers per think, a shared cursor, stop when a full pass changes nothing.
Compares the goal, zone and sub-zone tables with Dijkstra, and the two-level lookup
(zone time + in-zone time) with the true shortest time.
The graphs are random with dm6's size; the figures printed here are NOT book figures.
Usage: python3 -I workflow/tools/route_model.py
"""
import random, heapq, math
def build(n=124,deg=3.6,nz=13,ng=16,seed=1):
    r=random.Random(seed)
    pts=[(r.uniform(0,2000),r.uniform(-2000,0),r.uniform(-300,300)) for _ in range(n)]
    links=[[] for _ in range(n)]
    for a in range(n):
        near=sorted(range(n),key=lambda b:math.dist(pts[a],pts[b]))[1:9]
        for b in r.sample(near,min(len(near),r.choice([1,2,3,4,5,6]))):
            if len(links[a])<6 and b not in [x for x,_ in links[a]]:
                t=0.5 if r.random()<0.03 else math.dist(pts[a],pts[b])/320
                links[a].append((b,t))
    zone=[r.randrange(nz) for _ in range(n)]
    # 32-per-zone cap
    cnt={}
    for i in range(n):
        cnt[zone[i]]=cnt.get(zone[i],0)+1
    sidx={};c={}
    for i in range(n):
        c[zone[i]]=c.get(zone[i],0)+1; sidx[i]=c[zone[i]]
    goals={}
    for g in range(ng):
        goals.setdefault(g,[]).append(r.randrange(n))
    return n,links,zone,sidx,goals,nz
def emulate(G,workers=20,per=40):
    n,links,zone,sidx,goals,nz=G
    INF=1000.0
    gt=[[INF]*n for _ in goals]; zt=[[INF]*n for _ in range(nz)]; st=[[INF]*n for _ in range(33)]
    for g,ms in goals.items():
        for m in ms: gt[g][m]=0
    for i in range(n):
        zt[zone[i]][i]=0; st[sidx[i]][i]=0
    cursor=0; no_change=True; frames=0; visits=0
    done=False
    while not done:
        frames+=1
        for w in range(workers):
            count=0
            while True:
                m=cursor
                for (p,t) in links[m]:
                    for g in goals:
                        if gt[g][m]>t+gt[g][p]: no_change=False; gt[g][m]=t+gt[g][p]
                    if zone[m]==zone[p]:
                        for s in range(1,33):
                            if st[s][m]>t+st[s][p]: no_change=False; st[s][m]=t+st[s][p]
                    for z in range(nz):
                        if zt[z][m]>t+zt[z][p]: no_change=False; zt[z][m]=t+zt[z][p]
                count+=1; visits+=1
                cursor+=1
                if cursor==n:
                    cursor=0
                    if no_change: done=True; break
                    no_change=True
                if count==per: break
            if done: break
    return gt,zt,st,frames,visits
def dijk(links,src_set,n,restrict=None):
    d=[1000.0]*n; pq=[]
    # reverse graph: dist from node to nearest source along forward links
    rev=[[] for _ in range(n)]
    for a in range(n):
        for b,t in links[a]:
            if restrict is None or restrict[a]==restrict[b]: rev[b].append((a,t))
    for s in src_set: d[s]=0; heapq.heappush(pq,(0,s))
    while pq:
        x,u=heapq.heappop(pq)
        if x>d[u]: continue
        for v,t in rev[u]:
            if x+t<d[v]: d[v]=x+t; heapq.heappush(pq,(d[v],v))
    return d
if __name__=='__main__':
    bad=0;eq=0;tot=0;sent=0;fr=[]
    for seed in range(30):
        G=build(seed=seed); n,links,zone,sidx,goals,nz=G
        gt,zt,st,frames,visits=emulate(G); fr.append(frames)
        for g,ms in goals.items():
            d=dijk(links,ms,n)
            assert all(abs(a-b)<1e-9 for a,b in zip(d,gt[g])),('goal',seed)
        for z in range(nz):
            ms=[i for i in range(n) if zone[i]==z]
            d=dijk(links,ms,n)
            assert all(abs(a-b)<1e-9 for a,b in zip(d,zt[z])),('zone',seed)
        for i in range(n):
            pass
        for s in range(1,33):
            ms=[i for i in range(n) if sidx[i]==s]
            # per-zone in-zone distance to the member with index s of its own zone
            for z in range(nz):
                tgt=[i for i in ms if zone[i]==z]
                if not tgt: continue
                d=dijk(links,tgt,n,restrict=zone)
                for i in range(n):
                    if zone[i]==z: assert abs(d[i]-st[s][i])<1e-9,('sub',seed)
        # hierarchical estimate vs true shortest (all pairs)
        full=[dijk(links,[b],n) for b in range(n)]  # full[b][a]=a->b
        nearest={}
        for a in range(n):
            for z in range(nz):
                ms=[i for i in range(n) if zone[i]==z]
                if ms: nearest[(a,z)]=min(ms,key=lambda e:full[e][a])
        for a in range(n):
            for b in range(n):
                z=zone[b]; e=nearest[(a,z)]
                est=zt[z][a]+st[sidx[b]][e]
                true=full[b][a]
                tot+=1
                if true<1000:
                    assert est>=true-1e-9 or est>=1000,('under',seed,a,b,est,true)
                    if abs(est-true)<1e-9: eq+=1
                    elif est<1000: bad+=1
                    else: sent+=1
    print('frames per load (20x40 per frame):',min(fr),max(fr),sum(fr)/len(fr))
    print('pairs',tot,'exact',eq,'over',bad,'sentinel (1000 or more, route exists)',sent)
