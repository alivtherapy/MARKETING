# Builds preview/LATEST-lp-nad-preview.html: one offline file (assets inlined, tracking removed, gtag/fbq stubbed). Run from repo root.
import re,os,base64,sys
root='landing-pages/lp-nad'
s=open(root+'/index.html',encoding='utf8').read()
# strip tracking: only the head block between the tracking markers; stub the calls so page code still runs
a=s.index('<!-- ===== Tracking'); b=s.index('</noscript>',a)+len('</noscript>')
s=s[:a]+'<script>window.gtag=function(){};window.fbq=function(){};</script>'+s[b:]
mime={'webp':'image/webp','png':'image/png','jpg':'image/jpeg','svg':'image/svg+xml','woff2':'font/woff2','mp4':'video/mp4'}
cache={}
def sub(m):
    p=m.group(0)
    f=os.path.join(root,p)
    if not os.path.isfile(f): return p
    if p not in cache:
        cache[p]='data:%s;base64,%s'%(mime[p.rsplit('.',1)[1]],base64.b64encode(open(f,'rb').read()).decode())
    return cache[p]
s=re.sub(r'(?<![\w/:.])(?:img|fonts|assets)/[\w./-]+\.(?:webp|png|jpg|svg|woff2)',sub,s)
for name,mt in [('cell-explorer.js','text/javascript'),('cell-explorer.css','text/css')]:
    s=s.replace("'./explorer/"+name+"'","'data:"+mt+";base64,"+base64.b64encode(open(root+'/explorer/'+name,'rb').read()).decode()+"'")
# 3D explorer assets (RunPod run): hand them in as data URLs so the single-file preview works offline
keys=['energy','dna','sirtuins','autophagy','senescence','redox','clock','inflammation']
files=['assets/models/mito.glb','assets/models/senescent.glb']+['assets/loops/%s.mp4'%k for k in keys]+['assets/scenes/%s-900.webp'%k for k in keys]
mt={'glb':'model/gltf-binary','mp4':'video/mp4','webp':'image/webp'}
amap=','.join('"%s":"data:%s;base64,%s"'%(f,mt[f.rsplit('.',1)[1]],base64.b64encode(open(root+'/explorer/'+f,'rb').read()).decode()) for f in files)
s=s.replace("var CX3D_JS=","window.CX3D_ASSETS={"+amap+"};\n  var CX3D_JS=",1)
out='preview/LATEST-lp-nad-preview.html'
open(out,'w',encoding='utf8').write(s)
print(out,round(len(s)/1e6,2),'MB',len(cache),'assets','scripts',s.count('<script'),'tracking left',('clarity.ms' in s) or ('fbevents' in s) or ('googletagmanager' in s))
