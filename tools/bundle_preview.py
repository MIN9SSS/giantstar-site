import base64, re, sys, html as H
out_name=sys.argv[1]
pages=[('/','홈'),('/services/','서비스'),('/services/china-import/','중국 수입'),('/services/export/','수출 포워딩'),('/services/air/','항공 운송'),('/services/customs/','통관·FTA'),('/about/','회사소개'),('/faq/','FAQ'),('/contact/','견적 문의')]
cache={}
def datauri(path):
    if path not in cache:
        ext=path.rsplit('.',1)[-1]; mime={'png':'image/png','jpg':'image/jpeg'}[ext]
        cache[path]=f'data:{mime};base64,'+base64.b64encode(open(path.lstrip('/'),'rb').read()).decode()
    return cache[path]
hook='''<script>
document.addEventListener('click',function(e){var a=e.target.closest('a');if(!a)return;var h=a.getAttribute('href')||'';
var m=h.match(/^(\\/(?:services\\/[a-z-]+\\/|services\\/|about\\/|faq\\/|contact\\/)?)(#.*)?$/);
if(m&&h.charAt(0)==='/'){e.preventDefault();parent.postMessage({go:m[1],hash:m[2]||''},'*');}
else if(h.charAt(0)==='/'){e.preventDefault();alert('시안에서는 이 링크가 열리지 않습니다. 개시 후 실제 홈페이지에서 열립니다.');}},true);
</script>'''
frames=[]
for path,label in pages:
    f=('index.html' if path=='/' else path.strip('/')+'/index.html')
    s=open(f,encoding='utf-8').read()
    s=re.sub(r'(src|href)="(/assets/[^"]+\.(?:png|jpg))"', lambda m: f'{m.group(1)}="{datauri(m.group(2))}"', s)
    frames.append((path,label,s.replace('</body>',hook+'</body>')))
tabs=''.join(f'<button data-p="{p}">{l}</button>' for p,l,_ in frames)
ifr=''.join(f'<iframe data-p="{p}" srcdoc="{H.escape(s,quote=True)}"></iframe>' for p,_,s in frames)
out=f'''<!DOCTYPE html><html lang="ko"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>거성해운항공 홈페이지 시안</title>
<style>body{{margin:0;font-family:-apple-system,"Apple SD Gothic Neo","Malgun Gothic",sans-serif}}
.bar{{position:sticky;top:0;z-index:5;background:#C15710;color:#fff;padding:8px 10px;display:flex;gap:6px;flex-wrap:wrap;align-items:center;font-size:13px}}
.bar b{{margin-right:6px}} .bar button{{border:0;border-radius:999px;padding:5px 11px;font:inherit;font-weight:600;background:rgba(255,255,255,.2);color:#fff;cursor:pointer}}
.bar button.on{{background:#fff;color:#C15710}}
iframe{{display:none;width:100%;height:calc(100vh - 46px);border:0}} iframe.on{{display:block}}</style></head><body>
<div class="bar"><b>시안 페이지:</b>{tabs}</div>{ifr}
<script>
function go(p,hash){{document.querySelectorAll('iframe,.bar button').forEach(function(x){{x.classList.toggle('on',x.dataset.p===p)}});
var f=document.querySelector('iframe[data-p="'+p+'"]');try{{var d=f.contentWindow;if(hash){{var el=d.document.querySelector(hash);if(el)el.scrollIntoView();}}else d.scrollTo(0,0);}}catch(e){{}}}}
document.querySelectorAll('.bar button').forEach(function(b){{b.onclick=function(){{go(b.dataset.p)}}}});
window.addEventListener('message',function(e){{if(e.data&&e.data.go)go(e.data.go,e.data.hash)}});
go('/');
</script></body></html>'''
open(out_name,'w',encoding='utf-8').write(out)
