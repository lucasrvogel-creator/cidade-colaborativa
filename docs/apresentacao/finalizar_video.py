"""Adiciona legenda selecionável em português e verifica a decodificação do MP4."""
from pathlib import Path
import subprocess
import imageio_ffmpeg

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'storage/apresentacao'
ffmpeg=imageio_ffmpeg.get_ffmpeg_exe()
source=OUT/'CidadeColaborativa-apresentacao.mp4'
final=OUT/'CidadeColaborativa-apresentacao-final.mp4'
subprocess.run([ffmpeg,'-y','-hide_banner','-loglevel','error',
    '-i',str(source),'-i',str(OUT/'CidadeColaborativa-apresentacao.srt'),
    '-map','0:v:0','-map','0:a:0','-map','1:0','-c:v','copy','-c:a','copy',
    '-c:s','mov_text','-metadata:s:s:0','language=por',
    '-metadata:s:s:0','title=Português brasileiro',
    '-metadata','title=CidadeColaborativa — apresentação acadêmica',
    '-movflags','+faststart',str(final)],check=True)
check=subprocess.run([ffmpeg,'-hide_banner','-v','error','-i',str(final),
    '-map','0:v:0','-map','0:a:0','-f','null','-'],capture_output=True,text=True)
if check.returncode or check.stderr.strip():
    raise RuntimeError(check.stderr)
info=subprocess.run([ffmpeg,'-hide_banner','-i',str(final)],capture_output=True,text=True)
(OUT/'verificacao.txt').write_text(info.stderr+'\nDecodificação integral de vídeo e áudio: OK.\n',encoding='utf-8')
for seconds,name in [(5,'verificacao-inicio.jpg'),(246,'verificacao-codigo.jpg')]:
    subprocess.run([ffmpeg,'-y','-loglevel','error','-ss',str(seconds),'-i',str(final),
        '-frames:v','1','-update','1',str(OUT/name)],check=True)
print(info.stderr)
print('Decodificação integral: OK. Arquivo final:',final)
