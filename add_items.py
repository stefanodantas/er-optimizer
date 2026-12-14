"""Adds items on top of the base database (first 1495 items): Ritual Thrusting Shield, spells, cookbooks. Idempotent."""
import json,re,sys,os
B=os.path.dirname(os.path.abspath(__file__)) if "__file__" in globals() else "."
db=json.load(open(B+"/db.json",encoding="utf8"))[:1495]
WC=json.load(open(B+"/wc.json",encoding="utf8")); WT=json.load(open(B+"/wt.json",encoding="utf8"))
WC={k:v for k,v in WC.items() if int(k)<1495}
# --- Ritual Thrusting Shield (weapon calculation data comes from the game catalog)
db.append(dict(k="shield",t="Thrusting Shields",n="Ritual Thrusting Shield",w=10,g="Base",q=[13,12,0,0,0],a="Phy 135",c=100,sc="STR D · DEX D",sk="Shield Strike",e="",gb=55,l="Caelid Colosseum."))
ix=len(db)-1
CAT="/mnt/user-data/uploads/weapon-catalog.json"; REG="/mnt/user-data/uploads/regulation-tables.json"
if os.path.exists(CAT):
    C=json.load(open(CAT,encoding="utf8")); R=json.load(open(REG,encoding="utf8"))
    ES=sorted([c for c in C if c["baseName"]=="Ritual Thrusting Shield"],key=lambda c:c["affinityId"]); ST=["str","dex","int","fai","arc"]; out=[]
    for c in ES:
        g={k:v for k,v in (c.get("calcCorrectGraphIds") or {}).items() if k in "01234" and v}
        out.append([c["affinityId"],[[t,v] for t,v in c["attack"] if t<=4],[[s,x] for s,x in c["attributeScaling"] if s in ST],c["reinforceTypeId"],c["attackElementCorrectId"],g])
        k=str(c["reinforceTypeId"])
        if k not in WT["rf"]: WT["rf"][k]=[[round(e["attack"].get(str(t),1),4) for t in range(5)]+[round(e["attributeScaling"].get(s,1),4) for s in ST] for e in R["reinforceTypes"][k]]
        a=str(c["attackElementCorrectId"])
        if a not in WT["aec"]: WT["aec"][a]={t:[s for s,f in fl.items() if f] for t,fl in R["attackElementCorrects"][a].items() if t in "01234"}
        for gid in g.values():
            if str(gid) not in WT["cg"]: WT["cg"][str(gid)]=[[p["maxVal"],p["maxGrowVal"],p["adjPt"]] for p in R["calcCorrectGraphs"][str(gid)]]
    WC[str(ix)]=out
# --- spells
FIX={"Night Maiden's Mist":"O","Carian Retaliation":"S","Greyoll's Roar":"O","Howl of Shabriri":"O","Inescapable Frenzy":"O","Noble Presence":"O","Pest Threads":"O","Rejection":"O","Scarlet Aeonia":"O","Swarm of Flies":"O","Wrath of Gold":"O"}
for f in ("spells1.txt","spells2.txt"):
    for line in open(B+"/"+f,encoding="utf8"):
        line=line.strip()
        if not line: continue
        k,n,q,fp,sl,e,l=line.split("|",6); qi,qf,qa=[int(x) for x in q.split(",")]; sub=FIX.get(n,k[1])
        db.append(dict(k="spell",t="Sorceries" if k[0]=="S" else "Incantations",sub="Offensive" if sub=="O" else "Support",n=n,w=0,g="Base",q=[0,0,qi,qf,qa],fp=int(fp),sl=int(sl),e=e,l=l))
# --- cookbooks (from the crafting recipes document)
R=json.load(open(B+"/recipes_raw.json",encoding="utf8"))["recs"]
CB=re.compile(r"((?:[A-Z][A-Za-z'’\-]+ ){1,4}Cookbook \[\d+\])"); books={}
for r in R:
    loc=" ".join(r["loc"]); m=CB.search(loc)
    if not m: continue
    n=m.group(1).replace("’","'"); b=books.setdefault(n,{"rec":[],"locs":[]}); b["rec"].append(r)
    if loc not in b["locs"]: b["locs"].append(loc)
DLC=("Gravesite","Scadu","Shadow Keep","Belurat","Enir-Ilim","Rauh","Cerulean Coast","Ellac","Charo","Abyssal Woods","Jagged Peak","Realm of Shadow","Hornsent","Lands of Shadow","Castle Ensis","Bonny Village","Ancient Ruins of Rauh")
def clean(loc,name):
    t=loc.split(name,1)[-1].strip() if name in loc else loc
    t=re.sub(r"^(which|that) can (be )?","",t).strip()
    return (t[:1].upper()+t[1:]).rstrip(".")+"."
for n,b in books.items():
    series=n.rsplit(" [",1)[0]; loc=" ".join(clean(l,n) for l in b["locs"])
    rec="; ".join(f"{r['n']} ({', '.join(r['req'])}){(' – '+r['use'][0]) if r['use'] else ''}" for r in b["rec"])
    db.append(dict(k="cookbook",t="Cookbooks",sub=series,n=n,w=0,g="SOTE" if any(w in loc for w in DLC) else "Base",q=[0]*5,e="Unlocks: "+rec,l=loc))
for i,d in enumerate(db): d["ix"]=i
json.dump(db,open(B+"/db_full.json","w",encoding="utf8"),ensure_ascii=False,separators=(",",":"))
json.dump(WC,open(B+"/wc_full.json","w"),separators=(",",":")); json.dump(WT,open(B+"/wt_full.json","w"),separators=(",",":"))
import collections
print(len(db),"items |",dict(collections.Counter(d["k"] for d in db)),"| Ritual Thrusting Shield ix",ix,"affinities:",[e[0] for e in WC.get(str(ix),[])])
print("cookbooks SOTE:",[d["n"] for d in db if d["k"]=="cookbook" and d["g"]=="SOTE"])
