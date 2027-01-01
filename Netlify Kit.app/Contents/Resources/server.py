"""SoDam Netlify Kit • macOS backend. Python 3.11+."""
import json, os, re, secrets, shutil, signal, subprocess as sp, sys, tempfile, threading, time, tomllib, webbrowser
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.request import urlopen
from urllib.parse import urlsplit

os.umask(0o077)
base=Path(__file__).resolve().parent
home=Path.home()
store=home/'Library/Application Support/SoDam Netlify'
prefix=store/'cli'
work=store/'work'
work.mkdir(parents=True,exist_ok=True)
(work/'.git').mkdir(exist_ok=True)
(work/'package.json').write_text('{"name":"sodam-netlify","private":true}')
record=store/'sites.json'
saved=json.loads(record.read_text()) if record.exists() else {}
sample=base/'sample-site'
session=secrets.token_urlsafe(32)
mode=sys.argv[1] if len(sys.argv)>1 else 'home'
template=(base/'dashboard.html').read_text().replace('__KIT_TOKEN__',session).replace('__KIT_SCREEN__',mode)
job={}
local={}
selected=None
proc=None
lock=threading.Lock()
env=dict(os.environ,NETLIFY_TELEMETRY_DISABLED='1',NO_UPDATE_NOTIFIER='1',NO_COLOR='1')
env.pop('NETLIFY_SITE_ID',None)
def run(*args,cwd=work,site='',timeout=600):
    e=env.copy()
    if site:e['NETLIFY_SITE_ID']=site
    p=sp.run(args,cwd=cwd,env=e,text=True,errors='replace',stdin=sp.DEVNULL,capture_output=True,timeout=timeout)
    if p.returncode:
        if args[1]=='status' and 'NOT_LOGGED_IN' in p.stdout:return p.stdout
        if args[1] not in ('env:set','env:unset','status','api'):print(p.stderr[-1600:],flush=True)
        raise ValueError('명령 실패 · '+args[0]+' '+args[1]+' · 터미널과 로그인 상태를 확인하세요.')
    return p.stdout.strip()

def info():
    node=shutil.which('node')
    version=run('node','-v') if node else ''
    cli=shutil.which('netlify')
    valid=bool(node and tuple(map(int,version.strip('v').split('.')[:3]))>=(22,13,0))
    v=''
    login={'in':False,'name':''}
    if cli and valid:
        try:
            v=run('netlify','--version',timeout=15)
            s=json.loads(run('netlify','status','--json',timeout=12))
            login={'in':bool(s.get('loggedIn',s.get('account'))),'name':(s.get('account') or {}).get('Name','')}
        except (ValueError,OSError,sp.TimeoutExpired):pass
    return dict(node=dict(found=bool(node),ok=valid,version=version),cli=dict(found=bool(v),version=v,path=cli),login=login,winget=bool(shutil.which('brew')))

def require(ok,msg='작업 대상을 다시 확인하세요.'):
    if not ok:raise ValueError(msg)

def folder(b):
    p=Path(b['dir'])
    require(p==selected and home in p.parents and p.resolve(strict=True)==p and p not in base.parents and base not in p.parents and p!=base)
    require(p.relative_to(home).parts[0] not in ('Library','Applications') and not any(x.startswith('.') for x in p.relative_to(home).parts))
    require(p not in [home/x for x in ('Documents','Desktop','Downloads','Pictures','Music','Movies','Public')],'개인 폴더 안에서 웹 프로젝트 하나만 선택하세요.')
    return p

def scan(root):
    files=[]
    keys=[]
    suspicious=[]
    size=0
    require(root.is_dir(),'배포할 폴더가 없습니다. 먼저 빌드하세요.')
    def fail(e):raise e
    for here,dirs,names in os.walk(root,onerror=fail):
        dirs[:]=[d for d in dirs if d not in ('.git','.netlify','node_modules','.cache','.idea','.vscode','.github')]
        for name in dirs+names:
            f=Path(here)/name
            require(not f.is_symlink(),'심볼릭 링크를 제외해 주세요.')
        for name in names:
            f=Path(here)/name
            if name in ('.DS_Store','netlify.toml','package.json','package-lock.json','.gitignore'):continue
            require(f.is_file())
            rel=str(f.relative_to(root))
            if re.search(r'^(\.env|\.npmrc|\.netrc|id_rsa|id_ed25519|credentials|service.account)|\.(pem|key|p12|pfx|kdbx)$',name,re.I):keys.append(rel)
            if re.search('secret|token|password|private|backup|\\.sql$',name,re.I):suspicious.append(rel)
            files.append(rel)
            size+=f.stat().st_size
            require(len(files)<=20000,'파일이 2만 개를 넘습니다.')
    return dict(count=len(files),bytes=size,sample=sorted(files),keys=keys,suspicious=sorted(suspicious),links=[],unread=[],capped=False)

def inspect(p):
    cfg=p/'netlify.toml'
    require(not cfg.is_symlink())
    data=tomllib.loads(cfg.read_text()) if cfg.exists() else {}
    build=data.get('build',{})
    out=p/build.get('base','')/build.get('publish','')
    full=cfg.exists() or (p/'netlify/functions').exists() or (p/'package.json').exists()
    if not cfg.exists():
        out=next((p/x for x in ('dist','build','public') if (p/x/'index.html').is_file()),p)
    require(out.resolve()==out and (out==p or p in out.parents),'배포 경로가 프로젝트 밖이거나 링크입니다.')
    state=p/'.netlify/state.json'
    linked=json.loads(state.read_text()).get('siteId') if state.is_file() and state.resolve()==state else ''
    return dict(ok=True,dir=str(p),publishDir=str(out),mode='full' if full else 'static',buildCommand=build.get('command',''),needsParts=(p/'package.json').is_file() and not (p/'node_modules').exists(),linked=linked,saved=saved.get(str(p)),scan=scan(out if out.exists() else p),functions=bool(build.get('functions') or (p/'netlify/functions').exists()))

def api(name,**data):
    return json.loads(run('netlify','api',name,'--data',json.dumps(data)))
def sites():
    return [dict(id=s['id'],name=s['name'],url=s.get('ssl_url') or s.get('url'),admin=s.get('admin_url')) for s in json.loads(run('netlify','sites:list','--json'))]
def create(name,team):
    require(re.fullmatch('[a-z0-9][a-z0-9-]{0,62}',name) and re.fullmatch('[a-zA-Z0-9_-]+',team) and not team.startswith('-'))
    j=json.loads(run('netlify','sites:create','--name',name,'-a',team,'--disable-linking','--json'))
    return dict(id=j['id'],name=j.get('name',name))

def deploy(b,practice):
    require(b.get('confirm')=='YES')
    p=sample if practice else folder(b)
    prod=not practice and b.get('prod') is True
    require(not prod or b.get('publish')=='YES')
    full=False
    if practice:
        root=p
        sid=saved.get('practice')
    else:
        f=inspect(p)
        full=f['mode']=='full'
        require(not full or b.get('trust')=='YES')
        root=Path(f['publishDir'])
        sid=b.get('siteId')
    check=scan(root if root.exists() else p)
    require(not check['keys'] and check['count'] and check['suspicious']==b.get('ackSecrets',[]),'파일 목록 또는 민감한 파일을 확인하세요.')
    with tempfile.TemporaryDirectory() as tmp:
        if not full:
            for rel in check['sample']:
                dest=Path(tmp)/rel
                dest.parent.mkdir(parents=True,exist_ok=True)
                require((root/rel).resolve()==root/rel)
                shutil.copyfile(root/rel,dest)
        if not sid:
            if practice:
                team=api('listAccountsForUser')[0]['slug']
                sid=create('practice-'+secrets.token_hex(4),team)['id']
            else:sid=create(b['newName'],b['team'])['id']
        require(re.fullmatch('[a-zA-Z0-9][a-zA-Z0-9-]*',sid))
        saved['practice' if practice else str(p)]=sid
        record.write_text(json.dumps(saved))
        args=['netlify','deploy','--site',sid,'--json']
        if not full:args+=['--no-build','--dir',tmp]
        if prod:args+=['--prod']
        j=json.loads(run(*args,cwd=p if full else work))
        return dict(url=j['url' if prod else 'deploy_url'],prod=prod,siteId=sid,siteName=j.get('site_name'))

def action(b):
    a=b['act']
    if a=='node-install':return run('brew','install','node@24')
    if a in ('install','uninstall'):
        require(b.get('confirm')=='YES')
        run('npm',a,'--prefix',str(prefix),'--global','netlify-cli@27.33.0' if a=='install' else 'netlify-cli','--no-audit','--no-fund')
        if a=='install':return run('netlify','--version')
        return {}
    if a in ('login','logout'):
        sp.run(['netlify',a],cwd=work,env=env,check=True,timeout=600)
        return {}
    if a in ('parts','local-parts'):
        require(b.get('confirm')=='YES')
        run('npm','install',cwd=folder(b))
        return {}
    if a=='sites':return sites()
    if a=='teams':return [dict(slug=x['slug'],name=x.get('name')) for x in api('listAccountsForUser')]
    if a=='site-create':return create(b['newName'],b['team'])
    if a in ('practice','deploy'):return deploy(b,a=='practice')
    sid=b['siteId']
    require(re.fullmatch('[a-zA-Z0-9][a-zA-Z0-9-]*',sid))
    if a=='site-env':
        s=api('getSite',site_id=sid)
        account=s.get('account_slug') or s['account_id']
        names=sorted(x['key'] for x in api('getEnvVars',account_id=account,site_id=sid))
        shared=sorted(x['key'] for x in api('getEnvVars',account_id=account) if x['key'] not in names)
        return dict(names=names,shared=shared)
    if a in ('site-env-set','site-env-unset'):
        k=b['key']
        require(b.get('confirm')=='YES' and re.fullmatch('[A-Za-z_][A-Za-z_0-9]*',k))
        if a=='site-env-set':
            require(0<len(b['value'])<=5000)
            run('netlify','env:set','--force','--',k,b['value'],site=sid)
        else:run('netlify','env:unset',k,'--force',site=sid)
        return {}
    if a=='site-functions':
        rows=api('searchSiteFunctions',site_id=sid)
        if isinstance(rows,dict):rows=[rows]
        return dict(names=[f.get('name') or f.get('n') for x in rows for f in x.get('functions',[])])
    if a=='site-deploys':
        return dict(items=[dict(context=x.get('context'),state=x['state'],created=x.get('created_at'),title=x.get('title'),url=x.get('deploy_ssl_url') or x.get('deploy_url'),error=x.get('error_message')) for x in api('listSiteDeploys',site_id=sid)])
    if a=='site-logs':
        require(b['since'] in ('1h','24h','7d'))
        return dict(text=run('netlify','logs','--since',b['since'],site=sid,timeout=60)[-30000:])
    raise ValueError('지원하지 않는 작업입니다.')

def worker(b):
    try:job.update(result=action(b),ok=True)
    except Exception as e:job.update(error='failed',ok=False,log=str(e) if type(e)==ValueError else type(e).__name__+' · 터미널과 선택한 프로젝트를 확인하세요.')
    finally:job['running']=False

def watch(child):
    for line in child.stdout:
        line=re.sub(r'\x1b\[[0-9;]*m','',line)
        local['log']=(local['log']+line)[-12000:]
        url=re.search(r'http://(?:localhost|127\.0\.0\.1):[0-9]+',line)
        if url:local['url']=url[0]
    local.update(code=child.wait(),running=False)

def stop():
    if proc and proc.poll() is None:
        local['stopped']=True
        os.killpg(proc.pid,signal.SIGTERM)
        try:proc.wait(timeout=4)
        except sp.TimeoutExpired:os.killpg(proc.pid,signal.SIGKILL)

def route(path,b):
    global selected,proc
    if path=='info':return info()
    if path=='net':
        try:
            with urlopen('https://app.netlify.com/',timeout=6):return dict(net=True)
        except OSError:return dict(net=False)
    if path=='pick':
        r=sp.run(['/usr/bin/osascript','-e','POSIX path of (choose folder with prompt "웹 프로젝트 폴더를 선택하세요")'],capture_output=True,text=True)
        selected=Path(r.stdout.rstrip('\n')).resolve() if r.returncode==0 else None
        return dict(dir=str(selected) if selected else '')
    if path in ('inspect','local-inspect'):
        try:
            p=folder(b)
            if path=='inspect':return inspect(p)
            return dict(ok=True,dir=str(p),needsParts=(p/'package.json').exists() and not (p/'node_modules').exists(),kinds=['dev','build','functions'])
        except Exception as e:return dict(ok=False,message=str(e))
    if path=='local':return local.copy()
    if path=='local-stop':stop()
    if path=='local-start':
        p=folder(b)
        with lock:
            require(not local.get('running') and b.get('confirm')=='YES')
            kind=b['kind']
            args={'dev':['dev','--no-open'],'functions':['functions:serve'],'build':['build']}[kind]
            if not info()['login']['in']:args.append('--offline')
            if kind=='dev' and (p/'index.html').exists() and not (p/'netlify.toml').exists() and not (p/'package.json').exists():
                args+=['--dir',str(p),'--framework','#static']
            proc=sp.Popen(['netlify']+args,cwd=p,env=env,stdin=sp.DEVNULL,stdout=sp.PIPE,stderr=sp.STDOUT,text=True,errors='replace',start_new_session=True)
            local.clear()
            local.update(running=True,kind=kind,dir=str(p),log='',url='')
            threading.Thread(target=watch,args=(proc,),daemon=True).start()
    if path=='job':return job.copy()
    if path=='run':
        with lock:
            if job.get('running'):return dict(err='busy')
            job.clear()
            job.update(id=secrets.token_hex(8),running=True,log='')
            threading.Thread(target=worker,args=(b,),daemon=True).start()
            return dict(id=job['id'])
    if path=='removal-preview':
        return dict(items=[dict(label='키트 전용 Netlify CLI',path=str(prefix),exists=(prefix/'bin/netlify').exists())])
    if path=='open':
        if b['kind']=='help':sp.run(['/usr/bin/open','-a','TextEdit',str(base/'README.mac.md')])
        else:
            url=b['url']
            require(url.startswith('https://') or re.fullmatch(r'http://(localhost|127\.0\.0\.1):\d+',url))
            webbrowser.open(url)
    if path=='quit':threading.Thread(target=server.shutdown,daemon=True).start()
    return {}

class Handler(BaseHTTPRequestHandler):
    def log_message(self,*args):pass
    def respond(self,data,mime='application/json',status=200):
        raw=(data if isinstance(data,str) else json.dumps(data)).encode()
        self.send_response(status)
        self.send_header('Content-Type',mime+'; charset=utf-8')
        self.send_header('Content-Length',str(len(raw)))
        self.send_header('Cache-Control','no-store')
        self.send_header('Referrer-Policy','no-referrer')
        self.send_header('Content-Security-Policy',"default-src 'none'; img-src data:; style-src 'unsafe-inline'; script-src 'unsafe-inline'; connect-src 'self'; frame-ancestors 'none'; base-uri 'none'")
        self.end_headers()
        self.wfile.write(raw)
    def do_GET(self):
        if self.headers.get('Host')!=host:return self.respond({},status=403)
        if self.path=='/'+session+'/sample' and self.command=='GET':
            return self.respond((sample/'index.html').read_text(),'text/html')
        if self.path=='/'+session and self.command=='GET':return self.respond(template,'text/html')
        if not self.path.startswith('/api/') or self.headers.get('X-Kit-Token')!=session:return self.respond(dict(err='auth'),status=403)
        path=self.path[5:]
        try:
            b={}
            if self.command=='POST':
                require(self.headers.get('Origin')=='http://'+host)
                size=int(self.headers.get('Content-Length','0'))
                require(0<size<=1024*1024)
                b=json.loads(self.rfile.read(size))
            else:require(path in ('info','job','net','local','ping','removal-preview'))
            result=route(path,b)
        except Exception as e:
            result=dict(err='server')
        self.respond(result)
    do_POST=do_GET

if __name__=='__main__':
    server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
    host='127.0.0.1:'+str(server.server_port)
    url='http://'+host+'/'+session
    print('Netlify · 종료하려면 Control+C',url,flush=True)
    webbrowser.open(url)
    try:server.serve_forever()
    except KeyboardInterrupt:pass
    finally:stop();server.server_close()
