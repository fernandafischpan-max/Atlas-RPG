# Atlas 1.0.0-rc.2 — complemento da auditoria original

Esta atualização complementa `AUDITORIA-1.0.md`, que analisa as 456 linhas e os 18 capítulos dos requisitos. Não altera o objetivo de entregar um jogo histórico completo, mas não declara concluídas as partes sem evidências. A versão continua candidata à final.

| Capítulos afetados | Implementação nesta versão | Limitação ainda real |
|---|---|---|
| 4–5 | Cobertura consultável por cenário: países mapeados, referências de bandeiras, imagens externas em cache, indicadores históricos e simulados e campos políticos. Importação anual WDI para 1963–1967 e 2001–2005, limitada a cruzamento conservador de Estados. Referências anuais atualizam apenas métricas sem alteração de jogo, preservando fonte e confiança. | Séries anteriores/posteriores, territórios e todos os valores precisam de fontes e auditoria; importação real depende de rede. |
| 6–7, 11 | Cinco índices cívicos (apoio popular, apoio institucional, legitimidade, estabilidade, liberdade religiosa), exclusivamente simulados, com avaliação opcional estruturada pela IA. Valores iniciais ficam ausentes até avaliação; mudanças posteriores de no máximo cinco pontos por decisão, validadas atomicamente. Diagnóstico de conexão do provedor com uma requisição curta e sem dados da partida, habilitado por ATLAS_AI_PROBE. | IA autônoma para todo o mundo e todas as ações, recuperação de erros do provedor, política social e religiosa completa e validação das respostas reais ainda não concluídas. |
| 8 | Zonas virtuais de tabuleiro derivadas do índice abstrato existente; visíveis na ficha e destaque tracejado no mapa. Não são área geográfica, não alteram fronteiras nem permitem anexação automática. O tratado ainda depende da votação. | Não há frente espacial ou geometria territorial dinâmica, nem inventário histórico integral. |
| 9–10 | NPCs respondem a alianças/tratados por regras locais explicitamente identificadas; não criam compromissos militares automáticos. Consumo anual configurado pelo jogador, contabilizado em três ciclos, com escassez, saldo não negativo e registro idempotente. Preços unitários observados nas transações concluídas envolvendo tesouro virtual; não são preços históricos. | Mercado global de preços dinâmicos, demanda, rotas, recursos históricos completos, autonomia política e independência territorial complexa ainda parciais. |
| 12 | Eventos econômicos/climáticos configurados podem reduzir 1% de um estoque disponível; efeito explícito, limitado à simulação e persistido. Outros eventos permanecem alertas. | Catálogo e causalidade de todos os eventos ainda parciais. |
| 13, 16 | Testes de interface do mapa e integração entre interface real e API HTTP temporária, via relay de teste, em dois idiomas e dois usuários. | O navegador nativo continua bloqueando navegação externa/localhost no ambiente; relay não comprova cookies nativos nem acesso público. |
| 14 | Limite adicional por conta para mutações; teste de criação, abertura e integridade de backup de SQLite com dados sintéticos. Migration 010 aditiva. | Não é auditoria externa de segurança, carga de produção ou restauração de dados reais. |
| 15, 17, 18 | Correções, testes, documentação e versão executável. | Critério integral de 1.0 final ainda não atingido. |

Os demais módulos (contas, administração, comércio, presentes, votação, memória, relógio e regras de decisões) foram preservados; a auditoria RC1 permanece válida onde não modificada. Nenhum dado fictício é apresentado como observação histórica. Sem contratação de novos serviços.

## Testes locais

- `npm run check`: aprovado.
- `npm test`: 74 aprovados, 0 falhas.
- `python scripts/dashboard-fixture.py`: aprovado em português (1280px) e inglês (390px).
- `python scripts/browser-relay.py`: aprovado em dois usuários, backend HTTP real temporário, sem internet; não testa transporte nativo, cookies do navegador ou implantação remota.
- `python scripts/browser-smoke.py` / variante com interceptação HTTP: tentativa de navegação bloqueada por ERR_BLOCKED_BY_ADMINISTRATOR. Não considerada aprovada.
- Backup SQLite local: restauração em cópia separada, integridade, participantes, atribuições e estoque verificados por teste.
- Probe da IA: testes simulados de sucesso, credencial ausente, falha de autenticação e limite de utilização. O resultado real deve ser confirmado nos logs de implantação; não é evidência de qualidade de todas as decisões.

## Execução

Node >=22.13, `npm ci`, `npm run check`, `npm test`, `npm start`. Os comandos de backup, configuração de volume e API permanecem na documentação anterior. `ATLAS_AI_PROBE=true` permite uma chamada de diagnóstico ao iniciar; desative depois se não quiser a chamada em cada reinício. Nenhuma credencial deve ser publicada no código ou em chat. O provedor pode cobrar pela utilização.
