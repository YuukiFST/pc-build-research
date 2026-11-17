# AGENTS.md

Base de conhecimento para escolher o PC gamer de melhor custo-benefício, alimentada por vídeos de reviewers de hardware.
O usuário manda links do YouTube (às vezes a transcrição colada), e cada vídeo vira evidência registrada aqui.

## Perfil do usuário

- Joga em 1080p, no máximo 1440p.
- Mora numa cidade onde o ambiente chega com frequência a 40°C. Testes de laboratório rodam a cerca de 21-22°C, então pese temperatura de CPU, VRM e GPU com essa margem.
- Mora no Brasil. Os preços dos vídeos são em US$ (mercado dos EUA) e precisam ser confrontados com o mercado brasileiro.
- Responda em português.

## Fluxo para cada vídeo recebido

1. **Transcrever.** Rode a skill `youtube-transcript` com `--out sources/transcripts`.
   - Sem legenda (`no-captions`): use o texto colado pelo usuário, se houver, e anote na nota que a transcrição oficial está pendente.
   - Transcrição colada sem link: ache o URL com `yt-dlp --flat-playlist --print "%(id)s | %(channel)s | %(title)s" "ytsearch5:<canal> <tema>"`, baixe e confirme que o texto bate antes de usar.
   - Pronto quando a pasta do vídeo existe em `sources/transcripts/`, ou quando a pendência está anotada.
2. **Ler a transcrição inteira**, não só o começo e a conclusão.
3. **Escrever a nota** `videos/NN-slug.md`, com NN sequencial. Siga o formato das notas existentes (ex.: `videos/14-b850-roundup-sub-200.md`): metadados, setup de teste, tabelas de benchmark, conclusões do criador, relevância para a build.
   - Pronto quando **todo número que o criador apresenta** está numa tabela: FPS, 1% low, %, °C, W, dB, MHz, pontuação, preço com moeda e data.
4. **Atualizar a análise.** Adicione o vídeo à tabela do `README.md`. Se a evidência confirma, muda ou contradiz alguma decisão, atualize `analysis/build-recommendation.md` citando `(vídeo NN)`.
   Mantenha a seção **Pendências** em dia.
5. **Commitar** com Conventional Commits em inglês (ex.: `docs: add video 15 on PSU tier list`).
6. **Responder ao usuário** com as conclusões novas do vídeo e o impacto na build.

## Regras de evidência

- Cada afirmação na análise aponta para o vídeo que a sustenta.
  O que vier do conhecimento do agente, e não de um vídeo, leva a marca "inferência" ou "conhecimento geral".
- Quando dois vídeos se contradizem, registre os dois lados na análise em vez de escolher um em silêncio.
- As legendas são automáticas (`en-orig`). Número ou nome ilegível vira nota explícita ("a transcrição automática corta o número"), nunca um valor chutado.
- Dados antigos ficam, com a data do vídeo visível, porque preço e BIOS mudam com o tempo.
