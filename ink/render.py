# python3 render.py <page.html> still <t>.. -> still_<t>.jpg | vid <first> <end> <out.mp4>  (FPS=24)   run inside ink/
import sys,base64,subprocess,time,os,threading,http.server,functools
from playwright.sync_api import sync_playwright
page,mode=sys.argv[1:3];FPS=int(os.environ.get('FPS',24));here=os.path.dirname(os.path.abspath(__file__))
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=os.path.dirname(here)));threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport={'width':1080,'height':1920});pg.on('console',lambda m:print('C',m.text[:900]) if m.type=='error' and '404' not in m.text else None);pg.on('pageerror',lambda e:print('E',e))
    pg.goto(f'http://127.0.0.1:{srv.server_port}/{os.path.basename(here)}/{page}');pg.wait_for_function('window.ready',timeout=60000)
    im=lambda t:base64.b64decode(pg.evaluate(f'shot({t})').split(',')[1])
    if mode=='still':
        for t in sys.argv[3:]:s=time.time();open(f'still_{t}.jpg','wb').write(im(float(t)));print(t,round(time.time()-s,2))
    else:
        a,e,out=int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
        f=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-pix_fmt','yuv420p','-r',str(FPS),'tmp_'+out],stdin=subprocess.PIPE)
        for i in range(a,e):f.stdin.write(im(i/FPS))
        f.stdin.close()
        if f.wait()==0:os.rename('tmp_'+out,out)
    b.close()
