import re,json,sys
s=open('ext/b.html').read()
def span(t):
    m=re.search(r'(<script type="__bundler/'+t+r'">)(.*?)(</script>)',s,re.S);return m
mt=span('template'); t=json.loads(mt.group(2))
L=t.split('\n')
# lines are 1-based: deck-stage 444..1828 -> phone only (615 .. '</x-import>' on 1821)
head=L[:443]; tail=L[1828:]
phone=L[614:1820]+['      </x-import>']
wrap=['<div id="fzPhone" data-fz-root="" style="position:fixed;left:0;top:0;width:402px;height:874px;transform-origin:0 0;overflow:hidden;background:#000">']+phone+['</div>']
t2='\n'.join(head+wrap+tail)
init="state = { ...((function(){var q=new URLSearchParams(location.search).get('screen');return q?{screen:q,communityFrom:'home',notifFrom:'home',notifTab:'all',notifSeq:0}:{};})()), phoneFocus: false,"
assert t2.count('state = { phoneFocus: false,')==1
t2=t2.replace('state = { phoneFocus: false,',init)
a='<div sc-camel-on-click="{{ openNotif }}" role="button"'
assert a in t2
t2=t2.replace(a,'<div data-fz-bell="1" sc-camel-on-click="{{ openNotif }}" role="button"',1)
# fit the 402x874 phone into whatever frame we're in, hide the bundle's thumbnail/loader chrome
# the Notification center slide (?demo=notif): opens straight into the list, hidden until it is in place (no tap, no reload, no jump)
NOTIF=r'''<script>(function(){if(!/[?&]demo=notif/.test(location.search))return;
  /* Notification center slide: open straight into it, hidden until it is in place, so there is no jump or reload when the slide is reached */
  var st=document.createElement("style");st.textContent="html.fzN body{visibility:hidden}html.fzN *{transition:none!important;animation-duration:0s!important}";document.head.appendChild(st);document.documentElement.classList.add("fzN");
  var n=0;function bell(){return [].filter.call(document.querySelectorAll('[aria-label="Notifications"]'),function(e){var r=e.getBoundingClientRect();return r.width>0&&r.top>=0&&r.top<innerHeight/3;})[0];}
  function go(){var b=bell();if(!b){if(++n<60){setTimeout(go,50);return;}}else b.click();setTimeout(function(){document.documentElement.classList.remove("fzN");},350);}
  if(document.readyState==="loading")addEventListener("DOMContentLoaded",go);else go();})();</script>'''
fit='<style>.fzTap{position:fixed;z-index:99999;width:44px;height:44px;margin:-22px 0 0 -22px;border-radius:50%;background:rgba(255,255,255,.5);pointer-events:none;animation:fzTap .7s ease-out forwards}@keyframes fzTap{0%{transform:scale(.4);opacity:0}30%{transform:scale(1);opacity:1}100%{transform:scale(1.3);opacity:0}}</style>'+NOTIF+'<style>#__claude_design_branding,#__bundler_loading{display:none!important}html,body{background:#000!important}</style><script>(function(){function f(){var e=document.getElementById("fzPhone");if(!e)return;var k=Math.min(innerWidth/402,innerHeight/874);e.style.transform="scale("+k+")";}addEventListener("resize",f);setInterval(f,500);f();})();</script>'
t2=t2.replace('</body>',fit+'</body>',1) if '</body>' in t2 else t2+fit
out=s[:mt.start(2)]+json.dumps(t2).replace('</','<\\/')+s[mt.end(2):]
out=out.replace('<title>Bundled Page</title>','<title>DAZN social prototype</title>',1)
open(sys.argv[1],'w').write(out)
print(len(out))
