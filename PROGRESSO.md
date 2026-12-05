# ATLAS — registro de continuidade

Versão 0.2.0 (05/12/2026), etapas 1 e 2 iniciadas. Dia 1: fundação executável (Node.js 22, SQLite, sessões, permissões e servidores). Dia 2: migration 002, catálogo preliminar das quatro épocas, atribuição exclusiva por administrador, páginas de países, referências históricas separadas da simulação, importador local e renderizador SVG para mapas importados. Todos os indicadores estão indisponíveis e mapas ainda não importados. Os arquivos externos não puderam ser baixados por falha de DNS do ambiente. Catálogo não auditado, não confundir com dados oficiais. `npm run check` e `npm test`: 11 testes passaram. Não foram feitos testes visuais. Próximo: revisar/importar dados históricos licenciados e avançar para interface completa (dia 3); depois motor de simulação. Manter migrations, testes e README atualizados. Não apagar o código existente. Orçamento de tokens não medido.

Versão 0.2.1: conversor local NMC e GeoJSON normalizado com crosswalk revisado, relatório de cobertura e correções editoriais pontuais. DNS ainda bloqueado; nenhum indicador ou mapa acadêmico importado. Maddison e auditoria integral pendentes. Testes 12/12, incluindo conversão sintética; sem teste com arquivos originais. Etapa histórica permanece incompleta.

## 0.3.0
- Migração 003; motor de tempo, participação, decisões, memória, conflitos, acordos e votação; abas de interface.
- Adaptador de IA compatível com chat completions, com validação e efeitos limitados; sem teste real de provedor.
- 18 testes automatizados aprovados, incluindo regressões. Dados históricos, economia detalhada, NPC, ocupação, política, segurança de produção e validação visual permanecem incompletos. Ver README.

## 0.4.0 — Consolidação experimental
- Migration 004; ciclos de produção, transferência limitada, comércio estruturado com aceite e entregas atômicas, regra local NPC, política estruturada avaliada por IA, campanhas abstratas, cessar-fogo, votação configurável, eventos de alerta, configurações administrativas, relógio atualizado na UI, backup e conversor Maddison.
- 27 testes aprovados, sintaxe e servidor HTTP verificados, backup criado. Chromium bloqueado pelo ambiente; provedor real e bases originais não testados. Não é 1.0. Ver README atualizado e RELATORIO-TESTES.txt. O projeto permanece sem dados históricos importados e sem publicação.

## v0.4.1 — Preparação para hospedagem

Adicionados Dockerfile, railway.toml, healthcheck e configuração de produção com volume obrigatório no Railway. 30 testes locais passaram. Hospedagem ainda não publicada; precisa de conta autorizada.

## 0.4.1
Configuração Railway, Dockerfile, healthcheck e três novos testes aprovados; deploy remoto pendente.
