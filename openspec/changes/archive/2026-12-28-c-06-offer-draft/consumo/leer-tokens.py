import json,sys,glob,os,collections
# Uso: python leer-tokens.py <~/.claude/projects> <sesion>. La transcripcion cambia de carpeta al entrar a un worktree.
base=sys.argv[1]; sid=sys.argv[2]
files=glob.glob(os.path.join(base,'*',sid+'.jsonl'))+glob.glob(os.path.join(base,'*',sid,'**','*.jsonl'),recursive=True)
seen={}; first=last=None
for f in files:
    for line in open(f,encoding='utf-8'):
        try: e=json.loads(line)
        except ValueError: continue
        t=e.get('timestamp')
        if t: first=min(first or t,t); last=max(last or t,t)
        m=e.get('message')
        if isinstance(m,dict) and m.get('usage') and m.get('model')!='<synthetic>':
            seen[e.get('requestId') or m.get('id')]=(m['model'],m['usage'])
tot=collections.defaultdict(collections.Counter)
for model,u in seen.values():
    c=tot[model]; c['requests']+=1
    c['input']+=u.get('input_tokens',0); c['output']+=u.get('output_tokens',0)
    c['cache_read']+=u.get('cache_read_input_tokens',0)
    cc=u.get('cache_creation') or {}
    c['cache_write_5m']+=cc.get('ephemeral_5m_input_tokens',0); c['cache_write_1h']+=cc.get('ephemeral_1h_input_tokens',0)
    c['cache_write_total']+=u.get('cache_creation_input_tokens',0)
print(json.dumps({'session':sid,'files':len(files),'first':first,'last':last,'by_model':tot},indent=1))
