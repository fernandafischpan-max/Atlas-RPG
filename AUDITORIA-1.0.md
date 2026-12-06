# Atlas RPG — auditoria de requisitos e versão 1.0.0-rc.1

Base: documento original enviado pelo usuário (456 linhas, 18 capítulos), e código publicado anteriormente como 0.6.4. Esta é uma candidata à versão 1.0, não uma declaração de conclusão integral. Os dados históricos continuam separados da simulação. Não foram criados dados históricos fictícios para preencher lacunas.

## Revisão dos 18 capítulos

| Capítulo / linhas | Verificação e resultado | Limitações restantes |
|---|---|---|
| 1. Objetivo (7–21) | Contas, mundos independentes, atribuição de países, decisões livres, comércio, alianças, guerras abstratas, votos, interface PT/EN. | Simulação geopolítica avançada e tradução integral de todos os textos externos ainda incompletas. |
| 2. Erros anteriores (23–35) | Catálogo com centenas de entidades, SQLite, segredos no servidor, fontes/estimativas rotuladas, regras de combate sem derrota automática de NPCs. | Não é possível afirmar cobertura histórica integral nem funcionamento real da IA sem chamada autenticada bem-sucedida. |
| 3. Contas e permissões (37–53) | Cadastro, login, logout, scrypt, sessões, chaves, convites, histórico, pausa, administração e atribuição exclusiva de países. Recuperação por código previamente gerado. | Recuperação por e-mail não implementada; não há auditoria externa de segurança. |
| 4. Épocas e países (55–89) | 1914, 1933, 1962, 2000; catálogo preliminar de 644 fichas, campos de indicadores e metadados históricos, mapas e bandeiras com fontes; referências soviéticas específicas de 1924–1936 e 1955–1991. | Catálogo, todas as bandeiras históricas, todos os indicadores e fronteiras não auditados individualmente. Algumas imagens e mapas dependem de importação externa; desenhos locais são aproximações. |
| 5. Indicadores e tempo (91–115) | Relógio independente do navegador, pausa, quórum de 50%, inatividade explícita, memória; referências anuais verificadas e unidades compatíveis são usadas sem substituir indicadores alterados pela IA; ausência de referência preserva valores. | Séries anuais incompletas; falta cobertura dos modificadores de todos os sistemas econômicos e políticos. |
| 6. Decisões (117–143) | Texto livre, registro, limite de 12, uma declaração anual, efeitos estruturados validados, registro de falhas e proteção contra mudança de controlador durante avaliação. | Nem toda ação estruturada passa pelo agente: comércio e diplomacia usam regras determinísticas. A IA não tem cobertura de todos os tipos de efeito possíveis. |
| 7. IA independente (145–170) | Adaptador configurável, chave no servidor, contexto de decisões, indicadores, recursos, memória, relações e conflitos; limites de efeito e erros explícitos; conselheiro de leitura. | Chamada real do provedor não comprovada nesta atualização; decisões autônomas de NPCs e simulação anual integral por IA ainda não implementadas. |
| 8. Guerras (172–190) | Regras de concorrência e limite anual, conflitos entre NPCs, comparação abstrata, rodadas, desgaste, rendição, cessar-fogo e controle territorial registrado com votação para transferência. | Não há geometria territorial dinâmica, frente espacial completa, inventário militar histórico integral nem contagem realista de perdas e logística. Mantém-se simulação fictícia abstrata. |
| 9. Diplomacia (192–210) | Alianças, tratados, propostas e respostas, cancelamento, bloqueio de alianças duplicadas, votos de paz com prazo e regras de maioria. Tela agrupada por situação e destinatário. | Tratados de texto livre não executam automaticamente cláusulas arbitrárias; NPCs não negociam todas as modalidades. |
| 10. Economia e dependências (212–241) | Recursos, estoques, produção, orçamento, dívida, tesouro virtual, doações sem contrapartida, trocas imediatas, entregas anuais, aceite, cancelamento, controle de falta de estoque, histórico e NPC com regras locais. Dependência econômica limitada à produção, negociação de redução/autonomia ou término da extração. | Não há mercado completo com preços, consumo, rotas, toda a base de recursos, autonomia política plena, revoltas ou independência territorial. Calendário usa três ciclos de quatro meses para totalizar 12 meses. Tesouro é variável simulada, não riqueza histórica comprovada. |
| 11. Política e religião (243–268) | Propostas constitucionais/anticonstitucionais, mudanças de governo, ideologia e religião; definições de religiões fictícias persistidas após aprovação da IA. Glossário com fontes. | Apoio popular, elites, instituições, legitimidade e guerra civil não têm todos indicadores próprios e motor completo. Não são aplicadas penalidades automáticas por ideologia. |
| 12. Eventos (270–281) | Categorias e chance configurável, inclusive 0,5%, eventos e memória. | Catálogo e consequências não abrangem todos os fenômenos históricos; motor de efeitos ainda parcial. |
| 13. Interface (283–313) | Mapa, legenda, fichas de país, temas, abas, tutorial bilíngue, painel de comércio, confirmações, mensagens de erro. Teste isolado de painel em dois tamanhos/idiomas. | Frontend de ponta a ponta não integralmente validado; alguns rótulos de fontes e estados internos ainda em inglês. |
| 14. Arquitetura (315–343) | Node.js 22, JS nativo, SQLite relacional, 9 migrations, volume persistente, autorização no backend, validação de entrada, SQL parametrizado, cookies/origem, limites, scripts de backup e fontes externas documentadas. Escolha preserva a arquitetura existente e uma réplica. | Não é auditoria de segurança; testes de carga, restauração real e escalabilidade horizontal ainda pendentes. Não foi contratado novo serviço. |
| 15. Plano (345–401) | As 11 etapas foram abordadas ao longo das versões e a candidata mantém a aplicação executável. | Etapas 4, 8, 9, 10 e 11 ainda têm cobertura parcial; não equivalem a conclusão de todos os itens. |
| 16. Testes (403–427) | 64 testes automatizados aprovados, com cenários de dois usuários/países no backend. Matriz abaixo. | Navegação integral de dois usuários bloqueada no navegador local e dados externos não auditados. |
| 17. Conclusão (429–442) | Fundação e principais fluxos estão funcionais e testados. | Critério de conclusão integral não atingido. Por isso a versão é 1.0.0-rc.1. |
| 18. Entrega (444–455) | Este relatório, comandos, variáveis, fontes e limitações; código atualizado. | Verificação de dados e operação de produção exigem validação complementar. |

## Matriz dos 20 testes obrigatórios

| Nº | Requisito | Evidência / status |
|---|---|---|
| 1 | Contas/login/logout | Testes de fundação: aprovado |
| 2 | Servidor público/privado | Fundação: aprovado |
| 3 | Entrada pública e chave privada | Fundação: aprovado |
| 4 | Bloqueio de acesso privado | Fundação: aprovado |
| 5 | Permissões administrativas | Fundação: aprovado |
| 6 | Atribuição exclusiva | Fundação: aprovado |
| 7 | Bloqueio da 13ª decisão | Motor: aprovado |
| 8 | Segunda declaração anual | Motor: aprovado |
| 9 | Guerras simultâneas | Motor: aprovado |
| 10 | Participação de 50% | Motor: aprovado |
| 11 | Inatividade explícita vs ausência | Motor: aprovado |
| 12 | Pausa e retomada | Motor: aprovado |
| 13 | NPC contra NPC | Motor: aprovado |
| 14 | NPC não perde automaticamente | Simulação: aprovado |
| 15 | Ocupações e território | Parcial: controle registrado e votação testados, geometria/frentes ausentes |
| 16 | Prazo e resultado de votação | Motor: aprovado |
| 17 | Limites de produção subordinada | Simulação: aprovado |
| 18 | IA inválida não muda indicadores | Simulação/assessor/release: aprovado com provedor simulado |
| 19 | Celular e dois idiomas | Parcial: fixture visual isolado aprovado, fluxo integral bloqueado pelo Chromium (ERR_BLOCKED_BY_ADMINISTRATOR em localhost) |
| 20 | História separada de simulação | História/estimativas/release: aprovado |

## Instalação e testes

Node.js >=22.13. Na raiz do repositório:

```sh
npm ci
cp .env.example .env
npm run check
npm test
npm start
```

Testes locais: 64/64 aprovados. JavaScript nativo não exige transpilação; a verificação de sintaxe foi executada. Teste visual isolado: `python scripts/dashboard-fixture.py` (Playwright). O teste `python scripts/browser-smoke.py` requer Chromium com acesso a localhost e não foi concluído neste ambiente.

Variáveis: `HOST`, `PORT`, `APP_ORIGIN`, `COOKIE_SECURE`, `DB_PATH`, `ATLAS_EXTERNAL_DATA`, `AI_BASE_URL`, `AI_MODEL`, `AI_API_KEY`. Não publicar chaves em código ou chat. No Railway, preservar o volume e usar o endereço HTTPS. Backups: consultar HOSPEDAGEM.md e executar `npm run backup` com configuração correta; não há comprovação de restauração em produção.

## Fontes e critérios

- Banco Mundial, Correlates of War, Maddison Project e fontes documentadas nos importadores. Valores observados, estimativas, modelos e lacunas devem permanecer distinguíveis; nenhum número novo foi inventado como fato histórico. Não foi feita auditoria individual dos dados importados nesta atualização.
- Bandeiras soviéticas: Wikimedia Commons, arquivos Flag of the Soviet Union (1924–1936) e Flag of the Soviet Union (1955–1991), referências e atribuição registradas no código. A imagem é baixada e guardada localmente pelo servidor quando disponível; caso contrário há representação vetorial ilustrativa. A versão de 1933 não deve usar a versão de 1962. Referências modernas de outros países seguem a política previamente solicitada, sem afirmar que sejam bandeiras históricas.
- Não se adicionaram chaves ao repositório; credenciais previamente expostas devem ser substituídas pelo administrador.

## Próximas verificações

1. Testar o provedor real com credencial renovada e orçamento limitado, sem expor segredos.
2. Auditar cobertura por país/época, bandeiras e fronteiras, documentando lacunas e fontes.
3. Completar simulação econômica e política, visualização territorial abstrata e cenários de teste faltantes.
4. Executar navegador de ponta a ponta, carga, segurança e restauração de backup antes de declarar 1.0 final.
