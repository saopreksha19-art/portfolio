"""Refresh js/data.js (file lists, source text, commit history) from cloned repos.

1. Clone every repo listed in M into one folder, e.g. ~/repos
2. Run:  python tools/build_data.py ~/repos
"""
import subprocess,os,json,sys
R=os.path.join(os.path.abspath(os.path.expanduser(sys.argv[1])),'')
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','js','data.js')
# project id used in js/app.js -> repository name on GitHub
M={'retail':'retail-demand-forecasting-and-inventory-optimization','rag':'Research-paper-assistant-using-RAG','fse':'multi-threaded-file-search','dl':'deep-learning-time-series','loan':'loan-risk-analysis','drowsy':'Driver-Drowsiness-detection'}
ext={'.py':'Python','.cpp':'C++','.hpp':'C++','.sql':'SQL','.txt':'','.md':'','.yml':'','.toml':'','.csv':''}
out={}
for k,r in M.items():
    d=R+r
    fs=subprocess.check_output(['git','-c','core.quotepath=off','ls-files'],cwd=d,text=True,encoding='utf8').split('\n')[:-1]
    n=len(fs); files=[];lang={}
    log=subprocess.check_output(['git','log','--format=%ad|%h|%s','--date=short'],cwd=d,text=True,encoding='utf8').strip().split('\n')
    for f in fs:
        if f.startswith('vectordb/') and f.count('/')>1: continue
        p=d+'/'+f; s=os.path.getsize(p) if os.path.exists(p) else 0
        e=os.path.splitext(f)[1]; o={'p':f,'s':s}
        if ext.get(e): lang[ext[e]]=lang.get(ext[e],0)+s
        if (e in ext or f in('Dockerfile','CMakeLists.txt')) and s<21000 and not f.endswith('product_metrics.csv') and f!='README.md':
            o['t']=open(p,encoding='utf8',errors='replace').read()
        files.append(o)
    out[k]={'repo':r,'files':files,'n':n,'lang':lang,'log':[l.split('|',2) for l in log]}
    print(k,n,lang,len(log))
open(OUT,'w',encoding='utf8').write('// Generated from the public repositories: file lists, source text and commit logs.\nwindow.REPOS='+json.dumps(out,ensure_ascii=False).replace('</','<\\/')+';\n')
print('Wrote',os.path.normpath(OUT))
