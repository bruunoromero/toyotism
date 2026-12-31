# Video Factory

Planejador experimental de vídeos originais em inglês. O primeiro tema é a economia das salas VIP. O plano é um rascunho e o custo é uma meta. Nenhum provedor, pagamento ou publicação está ativo.

## Desenvolvimento e Codex

Use Node 24 com npm. Não há dependências externas para testar o planejador. Execute npm test e npm run plan. O ambiente do Codex pode usar node --version && npm test no setup com Node 24. Não precisa de credenciais de produção.

## Cloudflare

Com Wrangler instalado, rode wrangler dev e teste GET /health ou POST /plan com {"topic":"Airport lounges","shorts":3}. O Worker não armazena dados. Antes de expor rotas de processamento, adicione autenticação, cotas e limites de custo. Próxima etapa proposta: Workflows para coordenar etapas e R2 para mídia privada. Comparar o custo do FFmpeg em Containers com o Mac Mini.

## Protótipos

pilots/scripts.json contém os dois roteiros. Para recriar os vídeos silenciosos em Linux, instale Python 3, Pillow, FFmpeg com libx264 e Lato Bold. Na pasta pilots, defina LATO_FONT com o caminho do TTF e execute python render.py 0 ou python render.py 1. Os MP4 gerados são temporários. A narração dos pilotos está nos vídeos finais vinculados no Space. O renderizador experimental é específico desses dois roteiros.

Fonte histórica: https://www.nps.gov/articles/000/historic-hokenson-brothers-fishery-apis.htm
