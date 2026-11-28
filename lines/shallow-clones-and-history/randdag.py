import subprocess, random, os, shutil, sys
def g(cwd,*a):
    r=subprocess.run(["git",*a],cwd=cwd,capture_output=True,text=True); return r.returncode,r.stdout.strip()
root=sys.argv[1]; trials=int(sys.argv[2]); found=0; nones=0; total=0
for t in range(trials):
    random.seed(t); up=f"{root}/up{t}"; shutil.rmtree(up,ignore_errors=True); os.makedirs(up)
    g(up,"init","-q","-b","master"); g(up,"config","user.email","a@b"); g(up,"config","user.name","a")
    open(f"{up}/f","w").write("0"); g(up,"add","f"); g(up,"commit","-qm","0")
    br=["master"]
    for i in range(60):
        r=random.random(); b=random.choice(br)
        g(up,"checkout","-q",b)
        if r<0.15 and len(br)<6:
            nb=f"b{i}"; g(up,"checkout","-qb",nb); br.append(nb)
        elif r<0.45 and len(br)>1:
            o=random.choice([x for x in br if x!=b]); g(up,"merge","-q","--no-edit","-s","ours",o); continue
        open(f"{up}/f{i}","w").write(str(i)); g(up,"add","."); g(up,"commit","-qm",str(i))
    d=random.choice([3,5,8,12]); sh=f"{root}/sh{t}"; shutil.rmtree(sh,ignore_errors=True)
    g(root,"clone","-q","--no-local","--depth",str(d),"--no-single-branch",f"file://{up}",sh)
    # later fetches, as a long-lived custodian clone would do after branches move
    for i in range(10):
        b=random.choice(br); g(up,"checkout","-q",b)
        if random.random()<0.5 and len(br)>1:
            g(up,"merge","-q","--no-edit","-s","ours",random.choice([x for x in br if x!=b]))
        else:
            open(f"{up}/g{i}","w").write(str(i)); g(up,"add","."); g(up,"commit","-qm","g")
        g(sh,"fetch","-q","origin","+refs/heads/*:refs/remotes/origin/*")
    for a in br:
        for b in br:
            if a>=b: continue
            total+=1
            _,ms=g(sh,"merge-base",f"origin/{a}",f"origin/{b}"); _,mf=g(up,"merge-base",a,b)
            if not ms: nones+=1
            elif ms!=mf:
                found+=1; _,n=g(up,"rev-list","--count",f"{ms}..{mf}")
                print(f"trial {t} depth {d}: {a}/{b} shallow base {ms[:7]} true {mf[:7]}, {n} commits stale")
    shutil.rmtree(up); shutil.rmtree(sh)
print(f"pairs={total} wrong={found} none={nones}")
