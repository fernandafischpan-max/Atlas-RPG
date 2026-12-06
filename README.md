# ATLAS — Geopolítica histórica / Historical geopolitics

**Atualização 0.6.0:** consulte [ATLAS-0.6.md](ATLAS-0.6.md) para as novas funcionalidades, testes e limitações atuais. A descrição 0.4.0 abaixo documenta a fase anterior.

**Versão 0.4.0 — protótipo funcional, não versão 1.0 de produção.** O código inclui as quatro migrações e o desenvolvimento acumulado. `REQUISITOS.txt` contém o escopo original; `PROGRESSO.md` e `CHANGELOG-HISTORICO.md` documentam as etapas anteriores. O principal bloqueio é a ausência das bases históricas originais. Não há indicadores ou mapas históricos verificados incluídos.

## Instalação para iniciantes

Instale Node.js 22.13 ou superior (testado no 22.16) e Python 3 (necessário para os conversores e testes). Extraia o ZIP e abra o terminal na pasta `geopolitica`.

```sh
npm install
cp .env.example .env
npm start
```

No Windows PowerShell, use `Copy-Item .env.example .env` em vez de `cp`. Abra http://localhost:3000. Crie uma conta com uma senha de pelo menos 12 caracteres, crie um mundo, abra a aba Servidor e atribua um país a você. Para jogar com uma segunda conta, use outro perfil de navegador. As decisões livres ficam pendentes sem IA configurada. Os dados históricos e os recursos estão indisponíveis até a importação. Não há dependências npm externas.

## Configuração

| Variável | Finalidade |
|---|---|
| PORT | Porta HTTP, padrão 3000 |
| HOST | Interface de rede, padrão 127.0.0.1 |
| APP_ORIGIN | Origem exata para proteção de requisições; padrão http://localhost:3000 |
| COOKIE_SECURE | true para HTTPS |
| DB_PATH | Caminho persistente, padrão ./data/game.sqlite |
| AI_BASE_URL | Base HTTPS de uma API compatível com chat completions, por exemplo https://api.openai.com/v1 |
| AI_MODEL | Identificador do modelo disponível no provedor |
| AI_API_KEY | Segredo do provedor, exclusivamente no backend |

Não compartilhe .env, banco ou backups. A IA transmite o contexto e texto das decisões ao provedor configurado. Não inclua dados pessoais na partida. O código não inclui chave real. A integração usa um adaptador de chat completions, validação estrutural e limite por decisão de 2% por métrica; não é uma integração universal de todos os provedores. Respostas inválidas não alteram indicadores. A avaliação interrompida por reinício fica marcada para revisão; não é automaticamente reaplicada. Sem provedor, a IA é indisponível, e as regras locais são explicitamente identificadas.

## Regras implementadas

- Cadastro, sessão, logout, mundos públicos/privados, acesso por chave, administração, alteração de nome/visibilidade/duração, atribuição exclusiva de país, pausa, remoção de participante (não é banimento). Alterações de duração preservam a fração já transcorrida do ano.
- Catálogos preliminares em 1914, 1933, 1962 e 2000. Referência histórica separada do estado simulado. Mapa SVG utiliza apenas geometria importada, com navegação por teclado e lista de países. Ausências não viram zero.
- Relógio persistente no processo Node. Avanço anual exige prazo transcorrido e resposta explícita de pelo menos metade dos jogadores atribuídos; sem jogadores atribuídos, não avança. 12 decisões por país/ano, inclusive declaração de guerra, e uma declaração por ano. Decisões pendentes não avaliadas antes da virada são marcadas para revisão, sem efeitos tardios.
- Produção e transferências em três ciclos de quatro meses (meses 4, 8 e 12). Ciclos 4 e 8 ocorrem durante o relógio; ciclo 12 somente na virada com participação suficiente. A opção de quatro ciclos de quatro meses indicada no requisito criaria um ano de 16 meses; escolhemos o calendário de 12 meses. Cada transferência dependente tem teto de 25% da produção do período e do estoque. Relações de dependência são negociadas entre países controlados, sem anexação automática. O ciclo registra produção, não estima consumo ausente; faltam consumo, preços, tributação, dívida e orçamento completos.
- Comércio estruturado anual com quantidade, unidade, contrapartida opcional e duração, aceite e cancelamento. Entrega bilateral atômica ou falta registrada, sem estoque negativo. Propostas de comércio livres antigas são apenas registros; não transferem recursos. NPC pode responder a proposta estruturada por uma regra local de disponibilidade de estoque, sem avaliação de valor de mercado. Produção, comércio e dependências exigem estoques e unidades compatíveis importados.
- Guerras em campanhas abstratas, sem vitória automática de um lado por ser humano. Um país não pode participar de duas guerras simultâneas. O administrador pode criar conflito de cenário entre NPCs; não é uma IA autônoma. Quando os dois efetivos militares positivos estão disponíveis, o motor calcula um índice de jogo e desgaste abstrato. Sem dados, fica aguardando dados. O índice não representa percentual ocupado, baixas, frentes reais ou previsão de conflito. Cessar-fogo bilateral interrompe a campanha; a guerra continua aberta até aprovação de paz. Votação com maioria de elegíveis ou maioria dos votos sim/não, definida antes da abertura, prazo, eleitores congelados e contagem registrada; sem votos suficientes, rejeitada. A paz encerra o conflito sem anexar território.
- Propostas políticas de governo, ideologia e religião, por método constitucional ou extraconstitucional, com justificativa e avaliação da IA antes da aplicação; não há motor quantitativo de golpes, revoltas ou guerra civil. Mudanças livres não produzem números arbitrários. Não se toma decisão de política por jogador humano.
- Eventos opcionais de alerta econômico, chance anual padrão de 0,5%, desativados por padrão. Alertas fictícios registrados, sem alterar indicadores sem avaliação; não é uma biblioteca histórica completa de eventos.
- Interface em PT/EN com temas, abas, formulários conectados e atualização periódica do relógio. Alguns códigos de status, termos de fonte, conteúdo do jogador e respostas da IA ainda podem estar em inglês. Teste visual não concluído.

## Bases históricas — necessárias para uso real

O catálogo de 644 registros (126/139/150/229 por época) é editorial preliminar e não auditado, incluindo territórios dependentes. Os identificadores são internos. Não são contagens oficiais de Estados independentes. Atualmente, zero observações numéricas verificadas e zero polígonos históricos importados. Não foram usadas fronteiras modernas como históricas.

Fontes consultadas:
- Correlates of War, National Material Capabilities v7: https://correlatesofwar.org/data-sets/national-material-capabilities/ — população e capacidade material, 1816–2022. Consulte o codebook e a qualidade de cada série.
- Maddison Project Database 2023: https://research.rug.nl/en/datasets/maddison-project-database-2023/ — estimativas econômicas e população. Não use fronteiras modernas retrospectivas como entidades históricas.
- CShapes 2.0: https://icr.ethz.ch/data/cshapes/ — fronteiras históricas, 1886–2019, CC BY-NC-SA 4.0; obter autorização adequada para distribuição comercial ou usar alternativa licenciada.

O ambiente de desenvolvimento não conseguiu baixar as bases (falha DNS e tentativa de download direta malsucedida). Para importar localmente, baixe os arquivos de origem, revise os códigos e territórios, copie `data/history-crosswalk-template.csv` e preencha `epoch,entity_id,cow_code,map_id,review_notes,maddison_code`. O conversor aceita o CSV NMC (`year,ccode,tpop,milper`), CSV exportado da planilha Maddison 2023 (`countrycode,year,gdppc,pop`, população em milhares), e GeoJSON normalizado com `source_id,start_date,end_date` nas propriedades. Não é um normalizador direto do CShapes bruto; as datas devem estar em ISO e os intervalos inclusivos. A associação territorial tem de ser revisada antes de importar. O cálculo Maddison multiplica PIB per capita pela população em pessoas e registra PIB PPC em dólares internacionais de 2011 como estimativa. Sem observação válida não gera dado.

```sh
python3 scripts/prepare-history.py --crosswalk crosswalk.csv --nmc NMC.csv --maddison MPD.csv --geo normalized.geojson --out history.json
node scripts/import-history.mjs history.json data/game.sqlite
node scripts/history-coverage.mjs data/game.sqlite
```

O importador aceita JSON com listas opcionais `entities`, `indicators`, `maps`, `resources`. O formato anterior é descrito no `CHANGELOG-HISTORICO.md`. Recursos: `epoch,entity_id,resource,unit,stock,annual_production,source`. Esses dados são inseridos na referência e copiados ao criar novos mundos; não sobrescrevem partidas existentes. Importe antes de criar um mundo para receber valores iniciais. Fontes e valores devem ser revisados por humanos; o validador não prova veracidade. A importação de dados reais não foi testada. A conversão foi testada com dados sintéticos.

## Testes

```sh
npm run check
npm test
```

Executados no ambiente de desenvolvimento: verificação de sintaxe, 27 testes Node/Python aprovados, inicialização HTTP e backup consistente. A integração simulada da IA foi testada com respostas mock, inclusive falha e efeitos inválidos. O teste de Chromium foi bloqueado por `net::ERR_BLOCKED_BY_ADMINISTRATOR` ao acessar localhost. Não declare o teste visual aprovado. Para executá-lo em ambiente autorizado, instale Playwright (`pip install playwright`, `playwright install chromium`) e execute `python scripts/browser-smoke.py`; opcionalmente configure CHROMIUM_PATH. A suíte e o relatório acompanham o projeto. A validação de interface usa Chromium com viewport desktop/celular, não teste em dispositivo físico.

## Backup / atualização

```sh
npm run backup -- data/game.sqlite backups/atlas-antes.sqlite
```

Escolha um destino novo. O comando SQLite `VACUUM INTO` cria uma cópia consistente. Para restaurar, pare o servidor, preserve o banco e arquivos WAL/SHM atuais em outro local, coloque a cópia no caminho configurado e reinicie. Faça backup antes de aplicar migrations/importar dados. As migrations 001–004 são aplicadas automaticamente na abertura; esta versão preserva as anteriores.

## O que falta para 1.0

Bases históricas originais, cruzamento e auditoria de entidades, séries anuais e mapas licenciados; recursos e condições políticas iniciais; economia completa com consumo, impostos, dívida e orçamento; ocupação geográfica e tratados territoriais estruturados; NPC independente e eventos históricos causais; efeitos políticos complexos; recuperação/verificação de e-mail; teste real do provedor e tradução integral; testes de navegador/celular; migração PostgreSQL, worker dedicado, limitação distribuída, teste de carga e auditoria de segurança; deploy. SQLite foi escolhido para execução sem dependências externas e não deve ser apresentado como arquitetura validada para grande escala. O servidor não está publicado. Não há garantia de prazo ou consumo de tokens.

## English quick start

Install Node.js 22.13+ and Python 3, extract the project, run `npm install`, copy `.env.example` to `.env`, then `npm start`. Open http://localhost:3000, create an account and world, switch to English and assign a country on the Server tab. Run `npm run check` and `npm test`. Real historical datasets and maps are not bundled; import reviewed licensed data before starting new worlds. AI requires a configured server-side provider. This is a local functional prototype, not a production release. See the Portuguese sections for configuration, imports, tests and limitations.

## Hospedagem online (v0.4.1)

Veja [HOSPEDAGEM.md](HOSPEDAGEM.md) para publicação em Railway com volume persistente e HTTPS. Os testes locais desta versão passaram (30/30); o deploy real e build Docker não foram executados.

## Hospedagem online
Consulte [HOSPEDAGEM.md](HOSPEDAGEM.md) para publicar o beta privado.

### RC5 — cobertura do cenário
A aba de país **Cenário completo** contém 14 valores por entidade, com método e fonte. Parâmetros fictícios não são dados históricos e não alteram a partida. Consulte `ATLAS-RC5.md`.
