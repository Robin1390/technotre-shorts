# python3 align.py voice.mp3 ../scripts/x.md words.json : exact word times of the script in the voice file
from pocketsphinx import Decoder,Config
import re,json,sys,subprocess
a,b,c=sys.argv[1:4];raw=subprocess.run(['ffmpeg','-v','error','-i',a,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout
W=re.sub(r"[^a-z' ]",' ',' '.join(open(b).read().split('## Facts')[0].split('\n')[1:]).lower().replace('-',' ')).split()
d=Decoder(Config(samprate=16000));print('unknown words (add with add_word):',[w for w in set(W) if d.lookup_word(w) is None])
[d.add_word(*x.split('=',1),True) for x in sys.argv[4:]] # extra words, e.g. "swashplate=S W AA SH P L EY T"
d.set_align_text(' '.join(W));d.start_utt();d.process_raw(raw,full_utt=True);d.end_utt()
o=[(re.sub(r'\(\d\)','',s.word),round(s.start_frame/100,2),round((s.end_frame+1)/100,2)) for s in d.seg() if s.word[0] not in '<[(']
json.dump(o,open(c,'w'));print(len(o),'of',len(W));print(' '.join(f'{i}:{w}@{s}' for i,(w,s,e) in enumerate(o)),'end',o[-1][2])
