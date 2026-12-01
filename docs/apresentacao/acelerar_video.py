"""Cria versão de três minutos, preservando o tom da voz e sincronizando SRT."""
from pathlib import Path
import json,re,subprocess
import imageio_ffmpeg

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'storage/apresentacao'
ffmpeg=imageio_ffmpeg.get_ffmpeg_exe()
source=OUT/'CidadeColaborativa-apresentacao-final.mp4'
target=OUT/'CidadeColaborativa-apresentacao-3min.mp4'
info=subprocess.run([ffmpeg,'-hide_banner','-i',str(source)],capture_output=True,text=True).stderr
m=re.search(r'Duration: (\d+):(\d+):(\d+\.\d+)',info)
if not m:raise RuntimeError('Duração não identificada.')
duration=int(m[1])*3600+int(m[2])*60+float(m[3])
speed=duration/180
def convert(match):
    h,m,s,ms=map(int,match.groups())
    value=round(((h*3600+m*60+s)*1000+ms)/speed)
    h,value=divmod(value,3600000);m,value=divmod(value,60000);s,ms=divmod(value,1000)
    return f'{h:02}:{m:02}:{s:02},{ms:03}'
srt=(OUT/'CidadeColaborativa-apresentacao.srt').read_text(encoding='utf-8')
subtitle=OUT/'CidadeColaborativa-apresentacao-3min.srt'
subtitle.write_text(re.sub(r'(\d{2}):(\d{2}):(\d{2}),(\d{3})',convert,srt),encoding='utf-8')
subprocess.run([ffmpeg,'-y','-hide_banner','-loglevel','error',
    '-i',str(source),'-i',str(subtitle),'-map','0:v:0','-map','0:a:0','-map','1:0',
    '-vf',f'setpts=(PTS-STARTPTS)/{speed},fps=25',
    '-af',f'atempo={speed},apad','-t','180','-c:v','libx264','-preset','fast',
    '-crf','20','-pix_fmt','yuv420p','-c:a','aac','-ar','48000','-b:a','192k',
    '-c:s','mov_text','-metadata:s:s:0','language=por','-map_metadata','-1',
    '-movflags','+faststart',str(target)],check=True)
check=subprocess.run([ffmpeg,'-v','error','-i',str(target),'-map','0:v:0','-map','0:a:0','-f','null','-'],capture_output=True,text=True)
if check.returncode or check.stderr.strip():raise RuntimeError(check.stderr)
result=subprocess.run([ffmpeg,'-hide_banner','-i',str(target)],capture_output=True,text=True).stderr
(OUT/'verificacao-3min.txt').write_text(result+'\nDecodificação integral: OK\n',encoding='utf-8')
print(json.dumps({'velocidade':speed,'arquivo':str(target)},ensure_ascii=False))
print(result)
