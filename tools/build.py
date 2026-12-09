"""Genera index.html desde los JSON exportados de la base del artefacto.
Uso: python3 -I tools/build.py <dir_datos> <AAAA-MM-DD>
<dir_datos> contiene: opas/, roic-wacc/, situaciones-especiales/, seilern/, compounders/, meta/ (un JSON por documento)."""
import json,glob,sys,os
b,today=sys.argv[1].rstrip('/')+'/',sys.argv[2]
L=lambda c:[json.load(open(f)) for f in sorted(glob.glob(b+c+'/*.json'))]
m={k:json.load(open(b+'meta/%s.json'%f)) for k,f in [('roic','roic-wacc'),('sit','situaciones-especiales'),('seilern','seilern'),('comp','compounders')]}
data={'opas':L('opas'),'roic':L('roic-wacc'),'sit':L('situaciones-especiales'),'seilern':L('seilern'),'comp':L('compounders'),'meta':m}
here=os.path.dirname(os.path.abspath(__file__))
t=open(here+'/template.html').read()
t=t.replace('__DATA__',json.dumps(data,ensure_ascii=False).replace('</','<\\/')).replace('__TODAY__',today)
open(here+'/../index.html','w').write(t)
