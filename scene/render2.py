import sys,base64,subprocess,time,os
from playwright.sync_api import sync_playwright
mode=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    pg=b.new_page(viewport={'width':1080,'height':1920});pg.on('console',lambda m:print('C',m.text[:300]) if m.type=='error' else None);pg.on('pageerror',lambda e:print('E',e))
    pg.goto('http://127.0.0.1:8123/index2.html');pg.wait_for_function('window.ready',timeout=60000)
    im=lambda t:base64.b64decode(pg.evaluate(f'shot({t})').split(',')[1])
    if mode=='still':
        for t in sys.argv[2:]:
            s=time.time();open(f'ic_{t}.jpg','wb').write(im(t));print(t,round(time.time()-s,2))
    else:
        a,e,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        f=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-r','30','tmp_'+out],stdin=subprocess.PIPE)
        for i in range(a,e):
            f.stdin.write(im(i/30))
            if i%60==0:print(out,i,flush=True)
        f.stdin.close()
        if f.wait()==0:os.rename('tmp_'+out,out)
    b.close()
