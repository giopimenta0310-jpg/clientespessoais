# Margô dançando · teste v01

Primeiro teste técnico articulado, 06/12/2026. Não aprovado/publicado. Fundo sólido #FBF2E3, 720 × 1280, 24 fps, 13 segundos. Sem áudio: faixa musical ainda não escolhida.

## Fontes

- `assets/margo-em-pe-original.svg`: image 93 [Vectorized].svg enviado pela Giovanna.
- `assets/margo-dancando-original.svg`: image 92 [Vectorized].svg enviado pela Giovanna; referência de pose e fone.
- Gravação de atuação: WhatsApp Video 2026-12-06 at 14.08.30.mp4, fornecida pela Giovanna. Não copiar a inclinação, ambiente, rosto ou roupa da gravação.

Os SVGs são vetorização de silhueta e preenchimentos, sem articulações prontas. O teste usa recortes vetoriais do desenho original para cabeça, mãos, calça e sapatos. Mangas, junções da blusa e acessório de fone foram preparados em vetor para permitir movimento; não houve geração de nova personagem nem vídeo por IA. O corpo não é um único PNG deslizando.

## Sequência

0–2,1s: entrada pela direita com fone e balanço. 2,1–3,2s: dança no centro. 3,2–4,6s: mãos sobem e fone desce ao pescoço. 5–6,7s: pausa e movimentos de cabeça para os lados. 6,6–8,4s: recoloca fone. 8,4–10,8s: volta a dançar. 10,8–12,7s: sai pela esquerda. Início e fim vazios.

## Limites para revisão

Teste de articulação, não animação final. Dança ainda simples, de balanço e alternância de pernas; a preparação das mangas e a rotação de cabeça precisam de avaliação visual da Giovanna. Não confundir inclinação/pequeno deslocamento da cabeça com um giro completo de rosto. Timing deve ser ajustado à faixa escolhida. Pausa e retorno do áudio só serão sincronizados depois dessa escolha.

## Reprodução

`node animar.cjs --preview` produz poses de consulta. `node animar.cjs` produz frames e MP4. Requer Node, sharp e ffmpeg. Configure `SHARP_MODULE` para o módulo sharp instalado e `FFMPEG` para o executável; caminhos de fallback são do ambiente atual. Originais preservados. `renders/` contém derivados; não versionar a sequência inteira de frames.

Saída: `renders/margo-dancando-teste-v01.mp4`.
