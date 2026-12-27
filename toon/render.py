# python3 render.py <page.html> still <t> [<t>..]  ->  still_<t>.jpg
# python3 render.py <page.html> vid <first frame> <end frame> <out.mp4>   (FPS=24 SPEED=1.08 before the command set frame rate and playback speed)
import sys,base64,subprocess,time,os,threading,functools,http.server
from playwright.sync_api import sync_playwright
page,mode=sys.argv[1:3];FPS=int(os.environ.get('FPS',30));SPEED=float(os.environ.get('SPEED',1))
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=srv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport={'width':1080,'height':1920});pg.on('console',lambda m:print('C',m.text[:400]) if m.type=='error' and '404' not in m.text else None);pg.on('pageerror',lambda e:print('E',e))
    pg.goto(f'http://127.0.0.1:{srv.server_port}/{page}');pg.wait_for_function('window.ready',timeout=60000)
    im=lambda t:base64.b64decode(pg.evaluate(f'shot({t})').split(',')[1])
    if mode=='still':
        for t in sys.argv[3:]:
            s=time.time();open(f'still_{t}.jpg','wb').write(im(float(t)));print(t,round(time.time()-s,2))
    else:
        a,e,out=int(sys.argv[3]),int(sys.argv[4]),sys.argv[5]
        f=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-r',str(FPS),'tmp_'+out],stdin=subprocess.PIPE)
        for i in range(a,e):f.stdin.write(im(i/FPS*SPEED))
        f.stdin.close()
        if f.wait()==0:os.rename('tmp_'+out,out)
    b.close()
