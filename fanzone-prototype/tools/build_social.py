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
fit='<style>.fzTap{position:fixed;z-index:99999;width:44px;height:44px;margin:-22px 0 0 -22px;border-radius:50%;background:rgba(255,255,255,.5);pointer-events:none;animation:fzTap .7s ease-out forwards}@keyframes fzTap{0%{transform:scale(.4);opacity:0}30%{transform:scale(1);opacity:1}100%{transform:scale(1.3);opacity:0}}</style><script>(function(){if(!/[?&]demo=notif/.test(location.search))return;var played=false;function tap(){var b=document.querySelector("[data-fz-bell]");if(!b){setTimeout(tap,300);return;}var r=b.getBoundingClientRect(),t=document.createElement("i");t.className="fzTap";t.style.left=(r.left+r.width/2)+"px";t.style.top=(r.top+r.height/2)+"px";document.body.appendChild(t);setTimeout(function(){t.remove();},800);setTimeout(function(){b.click();},250);}function play(){if(played){try{sessionStorage.setItem("fzReplay","1")}catch(e){}location.reload();return;}played=true;setTimeout(tap,1800);}var rp=false;try{rp=sessionStorage.getItem("fzReplay");sessionStorage.removeItem("fzReplay")}catch(e){}if(rp){play();}addEventListener("message",function(e){var d=e.data||{};if(d.fz==="sync"||(d.fz==="shown"&&played))play();});if(window.parent===window)play();else if(!rp)setTimeout(function(){if(!played)play();},4000);})();</script><style>#__claude_design_branding,#__bundler_loading{display:none!important}html,body{background:#000!important}</style><script>(function(){function f(){var e=document.getElementById("fzPhone");if(!e)return;var k=Math.min(innerWidth/402,innerHeight/874);e.style.transform="scale("+k+")";}addEventListener("resize",f);setInterval(f,500);f();})();</script>'
t2=t2.replace('</body>',fit+'</body>',1) if '</body>' in t2 else t2+fit
out=s[:mt.start(2)]+json.dumps(t2).replace('</','<\\/')+s[mt.end(2):]
out=out.replace('<title>Bundled Page</title>','<title>DAZN social prototype</title>',1)
open(sys.argv[1],'w').write(out)
print(len(out))
