"""Monta apresentação a partir de capturas reais e narração autorizada.
Executar com Pillow, Pygments e imageio-ffmpeg no ambiente isolado.
Capturas e MP4 ficam em storage/apresentacao (não versionados).
"""
from pathlib import Path
import json, re, subprocess, textwrap, sys
from PIL import Image, ImageDraw, ImageFont, ImageOps
from pygments import lex
from pygments.lexers import PhpLexer
from pygments.styles import get_style_by_name
import imageio_ffmpeg

ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'storage/apresentacao'
SCENES=json.loads((ROOT/'docs/apresentacao/cenas.json').read_text(encoding='utf-8'))
FONT=Path('C:/Windows/Fonts')
def font(size,bold=False,mono=False):
    return ImageFont.truetype(str(FONT/('consola.ttf' if mono else 'segoeuib.ttf' if bold else 'segoeui.ttf')),size)
def wrapped(draw,text,xy,width,size=28,color='#d2e2ef',bold=False,spacing=10):
    f=font(size,bold);x,y=xy;line=''
    for word in text.split():
        candidate=(line+' '+word).strip()
        if draw.textlength(candidate,font=f)>width and line:
            draw.text((x,y),line,font=f,fill=color);y+=size+spacing;line=word
        else:line=candidate
    if line:draw.text((x,y),line,font=f,fill=color);y+=size+spacing
    return y

NOTES=[
 ['PROJETO ACADÊMICO','Monitoramento urbano','Rio do Sul · SC','PHP + MySQL'],
 ['CONSULTA','Categoria e bairro','Situação e período','Marcadores no mapa'],
 ['CIDADÃO','Descreve o problema','Indica a localização','Envia para análise'],
 ['ACOMPANHAMENTO','Descrição e localização','Situação do registro','Avisos ao autor'],
 ['OPERADOR','Consulta chamados','Justifica alterações','Gera histórico'],
 ['ADMINISTRADOR','Bairros e categorias','Contas e permissões','Avisos e informações'],
 ['FONTE IDENTIFICADA','555 ruas importadas','Consulta: 25/11/2026','Sem nível em tempo real'],
 ['DADOS DO SISTEMA','Contagens do banco','Gráficos por grupo','Demonstrações sinalizadas'],
 ['MVC','Model: dados','View: apresentação','Controller: requisições'],
 ['ROTAS','Endereço + método HTTP','Controlador responsável','Permissão no servidor'],
 ['REGRAS','Campos obrigatórios','Coordenadas válidas','Categoria e bairro ativos'],
 ['PERSISTÊNCIA','Conexão PDO','Consultas preparadas','Transações'],
 ['INTERFACE','PHP gera o HTML','Bootstrap e JavaScript','Escape de conteúdo'],
 ['ENTREGA','Código documentado','Histórico de commits','Melhorias futuras']
]

def excerpt(path):
    lines=(ROOT/path).read_text(encoding='utf-8-sig').splitlines()
    if path=='routes/web.php':
        chosen=[lines[i-1] for i in [11,16,17,18]]
        return '\n\n'.join(x.replace(", 'POST",",\n 'POST").replace(", 'GET",",\n 'GET") for x in chosen)
    if path.endswith('OccurrenceService.php'):
        return '\n'.join(lines[5:11]+['        // ...']+lines[15:17])
    if path.endswith('Database.php'):
        return '\n'.join(lines[19:22]+['','    // ...','']+lines[30:35])
    return '\n'.join([lines[2].replace('><','>\n<'),'',lines[4].split('<td><?= $r')[0].replace('><','>\n<')])

def code_panel(im,path):
    d=ImageDraw.Draw(im);d.rounded_rectangle((30,140,1500,956),radius=12,fill='#142432')
    d.text((58,163),path,font=font(24,mono=True),fill='#7fc5f4')
    d.line((58,207,1472,207),fill='#355064',width=2)
    source=excerpt(path);source='\n'.join('\n'.join(textwrap.wrap(line,96,replace_whitespace=False,drop_whitespace=False,subsequent_indent='    ')) if line else '' for line in source.splitlines())
    style=get_style_by_name('monokai');x=65;y=238;f=font(23,mono=True)
    for token,value in lex(source,PhpLexer(startinline=True)):
        color='#'+(style.style_for_token(token)['color'] or 'eeeeee')
        for j,part in enumerate(value.split('\n')):
            if j:x=65;y+=32
            if y>910:raise ValueError('Trecho excede a área: '+path)
            d.text((x,y),part,font=f,fill=color);x+=d.textlength(part,font=f)
    d.text((60,920),'Trecho do código do projeto · quebras visuais para leitura',font=font(18),fill='#8ea7bb')

def architecture(im):
    d=ImageDraw.Draw(im)
    boxes=[('NAVEGADOR','Envia a requisição HTTP'),('ROTA + CONTROLLER','Verifica acesso e coordena a resposta'),('MODEL + SERVIÇOS','Valida dados e consulta o MySQL'),('VIEW PHP','Produz a página HTML')]
    for i,(label,sub) in enumerate(boxes):
        y=155+i*190;d.rounded_rectangle((90,y,1410,y+138),radius=8,fill='#173c59',outline='#3b7fae',width=2)
        d.text((125,y+24),label,font=font(31,True),fill='white');d.text((125,y+75),sub,font=font(27),fill='#bbd4e7')
        if i<3:d.line((750,y+140,750,y+185),fill='#71c6ff',width=5);d.polygon([(739,y+172),(761,y+172),(750,y+185)],fill='#71c6ff')

def frames():
    OUT.mkdir(parents=True,exist_ok=True)
    for i,s in enumerate(SCENES):
        im=Image.new('RGB',(1920,1080),'#0b2133');d=ImageDraw.Draw(im)
        d.rectangle((0,0,1920,6),fill='#37a6ed')
        d.text((32,30),'CIDADECOLABORATIVA  /  APRESENTAÇÃO DO PROJETO',font=font(18,True),fill='#8db5d2')
        d.text((32,65),s['title'],font=font(39,True),fill='white')
        if 'image' in s:
            shot=Image.open(OUT/s['image']).convert('RGB');shot=ImageOps.contain(shot,(1470,816),Image.Resampling.LANCZOS)
            im.paste(shot,(30+(1470-shot.width)//2,140+(816-shot.height)//2))
        elif s['code']=='arquitetura':architecture(im)
        else:code_panel(im,s['code'])
        d=ImageDraw.Draw(im);d.line((1535,145,1535,950),fill='#355064',width=2)
        y=163;y=wrapped(d,NOTES[i][0],(1570,y),310,22,'#74c6ff',True)+30
        for note in NOTES[i][1:]:y=wrapped(d,note,(1570,y),310,29)+35
        d.text((32,1003),'PHP · MVC · PDO · MySQL',font=font(23),fill='#b2cede')
        d.text((1550,1003),f'{i+1:02d} / {len(SCENES):02d}',font=font(24),fill='#b2cede')
        d.text((540,1007),'Capturas reais · Exemplos acadêmicos · Narração por IA',font=font(18),fill='#8daabf')
        im.save(OUT/f'cena-{i+1:02d}.png')
    contact=Image.new('RGB',(960,270*7),'#0b2133')
    for i in range(len(SCENES)):
        thumb=Image.open(OUT/f'cena-{i+1:02d}.png');thumb.thumbnail((480,270));contact.paste(thumb,((i%2)*480,(i//2)*270))
    contact.save(OUT/'contato.jpg')

def render():
    audio=OUT/'narracao.mp3'
    if not audio.exists():raise SystemExit('Narração ainda não disponível; imagens prontas.')
    ffmpeg=imageio_ffmpeg.get_ffmpeg_exe()
    info=subprocess.run([ffmpeg,'-i',str(audio)],capture_output=True,text=True).stderr
    m=re.search(r'Duration: (\d+):(\d+):(\d+\.\d+)',info)
    duration=int(m[1])*3600+int(m[2])*60+float(m[3])
    weights=[len(s['text'].split()) for s in SCENES];total=sum(weights)
    # Se disponíveis, usa tempos revisados; caso contrário distribui por quantidade de palavras.
    timing=OUT/'tempos.json'
    durations=json.loads(timing.read_text()) if timing.exists() else [duration*w/total for w in weights]
    manifest=[];chapters=[];elapsed=0
    for i,seconds in enumerate(durations):
        video=OUT/f'trecho-{i+1:02d}.mp4';chapters.append(f'{int(elapsed)//60:02d}:{int(elapsed)%60:02d} {SCENES[i]["title"]}');elapsed+=seconds
        subprocess.run([ffmpeg,'-y','-loglevel','error','-loop','1','-framerate','25','-i',str(OUT/f'cena-{i+1:02d}.png'),'-t',str(seconds),'-vf',f'fade=t=in:st=0:d=0.35,fade=t=out:st={max(0,seconds-.35)}:d=0.35','-c:v','libx264','-preset','fast','-crf','20','-pix_fmt','yuv420p',str(video)],check=True)
        manifest.append("file '"+video.name+"'")
        print(f'Cena {i+1}/{len(SCENES)} renderizada',flush=True)
    (OUT/'lista.txt').write_text('\n'.join(manifest),encoding='utf-8')
    subprocess.run([ffmpeg,'-y','-loglevel','error','-f','concat','-safe','0','-i',str(OUT/'lista.txt'),'-i',str(audio),'-c:v','copy','-af','loudnorm=I=-16:TP=-1.5:LRA=11','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',str(OUT/'CidadeColaborativa-apresentacao.mp4')],check=True)
    (OUT/'capitulos.txt').write_text('\n'.join(chapters),encoding='utf-8')
    print(json.dumps({'duration':duration,'file':str(OUT/'CidadeColaborativa-apresentacao.mp4')},ensure_ascii=False))

if __name__=='__main__':
    frames()
    if '--render' in sys.argv:render()
