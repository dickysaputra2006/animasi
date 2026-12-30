import argparse, subprocess as sp, json, os
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument("media")
p.add_argument("output",type=Path)
p.add_argument("--model",type=Path)
p.add_argument("--fps",type=int,default=2,choices=range(1,31))
a=p.parse_args()
d=a.output
d.mkdir(parents=True,exist_ok=False)
info=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',a.media]))
(d/'media.json').write_text(json.dumps(info,indent=2))
k={s['codec_type'] for s in info['streams']}
def run(name,*args):
    with (d/name).open('w') as f:
        sp.run(['ffmpeg','-nostdin','-hide_banner','-nostats','-xerror','-i',a.media,*args],stderr=f,check=True)
if 'video' in k:
    run('gerak.log','-an','-vf','freezedetect=n=-55dB:d=0.6,blackdetect=d=0.25:pix_th=0.06','-f','null','-')
    run('frames.log','-an','-vf',f'fps={a.fps}:round=up,scale=360:480:force_original_aspect_ratio=decrease,pad=360:480:(ow-iw)/2:(oh-ih)/2,drawtext=text=%{chr(123)}pts{chr(125)}:fontsize=18:fontcolor=white:box=1:boxcolor=black:x=4:y=4,tile=4x4','-q:v','2',str(d/'sheet-%04d.jpg'))
if 'audio' in k:
    run('audio.log','-vn','-af','silencedetect=n=-40dB:d=0.45,volumedetect','-f','null','-')
else:
    print('TANPA AUDIO')
for log in d.glob('*.log'):
    for line in log.read_text(errors='replace').splitlines():
        if any(t in line for t in ['freeze_', 'black_start','silence_', 'max_volume:', 'mean_volume:']):
            print(line)
if a.model and 'audio' in k:
    os.environ['HF_HUB_OFFLINE']='1'
    m=a.model.resolve()
    for name in ['tokenizer.json','config.json','model.bin']:
        if not (m/name).is_file(): raise SystemExit('Kurang '+name)
    import av
    if av.__version__!='17.1.0': raise SystemExit('Pasang av==17.1.0 sesuai audit')
    from faster_whisper import WhisperModel
    model=WhisperModel(str(m),device='cpu',cpu_threads=os.cpu_count() or 2,compute_type='int8',local_files_only=True)
    segments,_=model.transcribe(a.media,language='id',word_timestamps=True,beam_size=5)
    def stamp(t):
        sec,ms=divmod(round(t*1000),1000)
        h,r=divmod(sec,3600)
        return f'{h:02}:{r//60:02}:{r%60:02},{ms:03}'
    words=[]
    with (d/'draft.srt').open('w',encoding='utf8') as f:
        for i,s in enumerate(segments,1):
            print(i,stamp(s.start)+' --> '+stamp(s.end),s.text.strip(),'',sep='\n',file=f)
            words.extend(w._asdict() if hasattr(w,'_asdict') else vars(w) for w in s.words or [])
    (d/'kata.json').write_text(json.dumps(words,ensure_ascii=False,indent=2),encoding='utf8')
    if not words: print('Tidak ada kata terdeteksi')
else: print('Transkripsi dilewati')
