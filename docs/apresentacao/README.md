# Apresentação acadêmica

O vídeo usa capturas reais do site, trechos selecionados do código e narração por IA em português brasileiro. Não utiliza dados de usuários reais nem mostra credenciais. As telas foram capturadas em uma sessão administrativa; a narração esclarece a diferença entre os três perfis.

O formato é uma apresentação narrada com cenas, e não uma gravação contínua de cliques. Os formulários apresentados como exemplo não foram enviados. O roteiro não afirma que houve atendimento oficial ou registro real de problema urbano.

## Arquivos

- `cenas.json`: sequência de cenas e texto da narração.
- `roteiro.md`: versão legível para estudar e apresentar.
- `montar_video.py`: montagem reproduzível com capturas e áudio locais.
- `storage/apresentacao/CidadeColaborativa-apresentacao-final.mp4`: vídeo final local, Full HD, cerca de 5 minutos e 6 segundos, com legenda selecionável em português.
- `storage/apresentacao/CidadeColaborativa-apresentacao.srt`: legenda separada para outros reprodutores.
- `storage/apresentacao/CidadeColaborativa-apresentacao-3min.mp4`: versão acelerada para três minutos, com tom de voz preservado e legendas ajustadas.
- `storage/apresentacao/narracao.mp3`: áudio gerado no ElevenLabs, voz Caio.
- `storage/apresentacao/capitulos.txt`: início de cada capítulo.

Capturas, áudio, MP4 e arquivos intermediários ficam em `storage/`, ignorado pelo Git. O roteiro e o programa de montagem são versionados. Nenhuma publicação em rede social foi realizada.

## Montagem local

Dependências Python: Pillow, Pygments e imageio-ffmpeg. O programa utiliza as fontes Segoe UI e Consolas disponíveis no Windows.

```powershell
storage/video-venv/Scripts/python.exe docs/apresentacao/montar_video.py --render
storage/video-venv/Scripts/python.exe docs/apresentacao/finalizar_video.py
storage/video-venv/Scripts/python.exe docs/apresentacao/acelerar_video.py
```

É necessário ter as capturas citadas em `cenas.json` e o áudio `narracao.mp3` em `storage/apresentacao/`. O arquivo opcional `tempos.json` fornece a duração sincronizada de cada cena.
