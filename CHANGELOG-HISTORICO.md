# ATLAS — Geopolítica histórica

Versão 0.1.0 — Dia 1: fundação multiplayer. Nome provisório escolhido para o projeto.

## Executar localmente

Instale Node.js 22.13 ou superior (testado com 22.16). Não há dependências npm externas nesta versão.

```sh
npm install
cp .env.example .env
npm start
```

No Windows PowerShell, substitua `cp` por `Copy-Item .env.example .env`. Abra http://localhost:3000. Use duas janelas de navegador (uma anônima) para criar contas distintas e testar a entrada em mundos. O endereço deve corresponder a APP_ORIGIN. Para desligar, pressione Ctrl+C.

## Verificação

```sh
npm run check
npm test
```

Os testes iniciam um servidor HTTP real em porta temporária, criam duas contas e um banco SQLite temporário. O banco de teste não usa os dados da aplicação.

## Configuração

| Variável | Uso |
|---|---|
| PORT | Porta HTTP, 3000 por padrão |
| HOST | Interface de rede, 127.0.0.1 por padrão |
| DB_PATH | Caminho do SQLite, ./data/game.sqlite por padrão |
| COOKIE_SECURE | true para cookies enviados apenas por HTTPS |
| APP_ORIGIN | Origem exata autorizada para alterações; em produção deve ser HTTPS |

Nenhuma chave de IA é necessária nesta fase. Não publique o arquivo .env ou banco de dados. Para uso fora do computador local, configure HTTPS, proxy confiável e controles de implantação. Não exponha esta versão diretamente à internet como serviço de produção.

## Arquitetura

- `src/server.js`: inicialização HTTP.
- `src/app.js`: rotas, autorização, autenticação e validação.
- `src/db.js`: conexão, transações e aplicação automática de migrations.
- `migrations/001.sql`: usuários, sessões, mundos, participantes e auditoria.
- `public/`: interface HTML/CSS/JS, português e inglês, temas claro/escuro.
- `test/`: testes de integração.

Node.js e SQLite foram escolhidos para permitir execução imediata sem dependências externas. SQLite é um banco relacional real, mas o módulo node:sqlite em Node 22 emite aviso experimental. PostgreSQL e um processo separado de simulação serão necessários antes de ampliar o serviço. O frontend usa JavaScript nativo em vez de React nesta fase, sem dependências de CDN.

## Segurança e persistência

Senhas usam scrypt com salt individual; sessões e chaves privadas são aleatórias e armazenadas apenas como hashes. Cookies HttpOnly, SameSite=Strict e Secure configurável. Mutações exigem origem autorizada. Consultas parametrizadas, autorização por associação ao mundo, limites locais por IP, cabeçalhos de segurança e auditoria de mudanças administrativas. Chaves privadas são mostradas somente ao criar ou rotacionar. A remoção de participante não equivale a banimento; ele pode retornar se tiver acesso válido. Limites locais não são distribuídos e desaparecem ao reiniciar; o proxy de produção precisa de controles próprios. LocalStorage guarda somente idioma e tema.

Para backup local consistente, pare o servidor e copie o diretório data completo para uma pasta protegida; para restaurar, pare o servidor, preserve uma cópia dos dados atuais e substitua o diretório data pelo backup. Não copie apenas o arquivo principal enquanto o SQLite estiver em uso. Teste a restauração antes de depender dela em produção.

## Estado e limites

Implementado: contas, login/logout, mundos públicos/privados, entrada por chave, lista de mundos atuais, administrador participante, rotação de chave, remoção, configuração inicial de época e duração do ano, estado de pausa, auditoria interna, interface bilíngue inicial. O relógio ainda não avança; pausa é apenas estado persistido. A listagem atual tem limite de 500 registros e não inclui histórico de mundos removidos. Recuperação de senha depende de serviço de e-mail. Ainda não há verificação de e-mail, edição geral de configurações, atribuição de países, dados históricos, mapa, motor de simulação, economia, guerras, IA, votação ou deploy público. Nenhum indicador histórico foi inventado. Testes de interface em navegador/celular e auditoria de segurança de produção ainda não foram realizados.

## Continuidade — Dia 2

Preservar migrations existentes; criar uma migration nova para entidades históricas, fontes, indicadores de referência e estado simulado, importadores e atribuição de países. Buscar fontes confiáveis com licenças compatíveis. Marcar ausências e aproximações explicitamente. Executar os testes anteriores e novos antes de arquivar a próxima versão.

## Dia 2 — entidades históricas e atribuição

A versão 0.2.0 acrescenta a migration 002. Ao abrir um banco da versão 0.1.0, mundos existentes sem países recebem o catálogo da sua época automaticamente; os dados de contas e servidores são preservados. Faça backup antes de atualizar. O administrador pode atribuir ou remover um país de qualquer participante, inclusive de si mesmo. Cada participante tem no máximo um país, e cada país tem no máximo um participante por mundo. A remoção de um participante libera a entidade. Na tela do mundo, a lista de países pode ser pesquisada em português e inglês; clique para consultar as referências e o estado inicial simulado.

### Limitação histórica importante

O catálogo inicial de `data/catalog.mjs` é uma lista editorial **preliminar**, não uma extração verificada das bases científicas. Adotamos 1º de janeiro como data de início de cada cenário. Nomes, dependências, datas e limites precisam de auditoria individual; identificadores ISO-like são identificadores internos, não uma afirmação de soberania ou continuidade territorial. Alguns territórios são subdivisões aproximadas. Não é um catálogo mundial definitivo. O sistema possui 126 entradas para 1914, 139 para 1933, 150 para 1962 e 229 para 2000. Esses totais incluem dependências e não representam números oficiais de Estados independentes.

As fontes candidatas, consultadas nesta etapa, são:
- Correlates of War Project, State System Membership v2024: https://correlatesofwar.org/data-sets/state-system-membership/ — Estados e datas de pertencimento ao sistema internacional; não cobre todas as dependências.
- Correlates of War, National Material Capabilities v7: https://correlatesofwar.org/data-sets/national-material-capabilities/ — população e capacidades materiais; consultar codebook para unidades, qualidade e cobertura.
- Maddison Project Database 2023: https://www.rug.nl/ggdc/historicaldevelopment/maddison/releases/maddison-project-database-2023?lang=en — estimativas históricas econômicas; não assumir que fronteiras retrospectivas equivalem às entidades da partida.
- Schvitz et al. (2022), CShapes 2.0: https://icr.ethz.ch/data/cshapes/ — fronteiras históricas, CC BY-NC-SA 4.0. Antes de distribuição comercial, obter licença apropriada ou utilizar outra fonte compatível.

O ambiente não conseguiu resolver o host externo para baixar os arquivos. Nenhum valor numérico foi importado das fontes nesta versão. Todos os quatro indicadores iniciais estão indisponíveis (NULL, não zero). Nenhum mapa real foi importado; a tela mostra aviso de indisponibilidade. Não foram usadas fronteiras modernas como substituição.

### Importar dados históricos revisados

Baixe os arquivos originais nos sites acima, confira as licenças e codebooks, converta os identificadores e unidades para os campos descritos abaixo, e salve um JSON local. O importador não converte automaticamente CSV, XLSX ou GeoJSON bruto de terceiros. Ele verifica estrutura, unidades, referências e coordenadas, mas **não verifica a veracidade da fonte**. A classificação de confiança é responsabilidade de quem prepara os dados. Execute com o servidor desligado:

```sh
node scripts/import-history.mjs dados-revisados.json ./data/game.sqlite
```

Use o caminho real do banco indicado na sua configuração (`DB_PATH`, consulte `.env.example`). O arquivo aceita três listas opcionais: `entities`, `indicators`, `maps`. Cada entidade contém `epoch`, `id`, `pt`, `en`, `kind` (`state`, `empire`, `dependent`), `parent` (ID ou null), `source`, `confidence` (`verified` ou `preliminary`). Cada indicador contém `epoch`, `entity_id`, `metric`, `reference_year`, `value`, `unit`, `source`, `confidence` (`verified`, `estimate`, `unavailable`), `notes`. Métricas permitidas: `population` e `military_personnel` em `persons`; `gdp_nominal` em `USD current`; `gdp_ppp` em `international dollars (2011)`. Não converta uma série de outra base monetária simplesmente trocando seu rótulo. Cada mapa contém `epoch`, `source`, `confidence` (`historical` ou `approximation`), `notes`, `geojson` (FeatureCollection de Polygon/MultiPolygon, coordenadas longitude/latitude, cada feature com `properties.entity_id`). A interface desenha o mapa local em SVG, com cliques para consulta; a lista oferece alternativa por teclado. A projeção equiretangular simples ainda não trata corretamente todas as geometrias que atravessam o antimeridiano. A importação é transacional e não altera os indicadores simulados existentes. Novos mundos recebem os dados importados. Atualizar a composição de mundos existentes após novas importações exige uma política futura de migração de partidas. As referências consultadas podem ser atualizadas pelo importador; não há versionamento completo de revisões nesta etapa.

### Verificação da versão 0.2.0

`npm run check` e `npm test` passaram no Node.js 22.16.0. Os 11 testes incluem os oito da fundação e três novos testes de catálogo, isolamento, atribuições, referência histórica separada e indisponibilidade explícita. Ainda não houve teste visual em navegador nem auditoria de segurança independente. A simulação anual, decisões, guerras e IA continuam pendentes.

## Revisão histórica 0.2.1 — preparação de fontes externas

O catálogo continua editorial e não auditado. Foram corrigidos alguns nomes de 1933 e a representação de Congo e Iugoslávia em 2000 para novas instalações; bancos existentes não são alterados retroativamente por essas correções. Não há dados acadêmicos brutos incluídos. Baixe NMC v7 em https://correlatesofwar.org/data-sets/national-material-capabilities/ e CShapes 2.0 em https://icr.ethz.ch/data/cshapes/ (CC BY-NC-SA 4.0: não distribuir comercialmente sem autorização). Maddison 2023: https://www.rug.nl/ggdc/historicaldevelopment/maddison/releases/maddison-project-database-2023?lang=en .

O conversor Python 3 (sem dependências externas) aceita o CSV NMC com colunas `year,ccode,tpop,milper` e um GeoJSON previamente normalizado conforme o codebook da fonte: `source_id,start_date,end_date` nas propriedades, datas ISO inclusivas, geometria Polygon/MultiPolygon em longitude/latitude. Não é um conversor direto do arquivo bruto CShapes. Copie `data/history-crosswalk-template.csv` e preencha uma linha por entidade/época, com códigos conferidos manualmente e justificativa em `review_notes`. Não associe automaticamente países modernos a impérios históricos. O mapa parcial é explicitamente marcado como aproximação; registros ausentes não viram zero. O conversor NMC trata os valores como estimativas, não certifica a qualidade de cada observação. O importador JSON existente também aceita indicadores econômicos normalizados; conversão Maddison ainda pendente.

```sh
python3 scripts/prepare-history.py --crosswalk crosswalk.csv --nmc NMC.csv --geo normalized.geojson --out history.json
node scripts/import-history.mjs history.json data/game.sqlite
node scripts/history-coverage.mjs data/game.sqlite
```

Substitua `data/game.sqlite` pelo caminho efetivamente configurado na aplicação. Faça backup antes de importar. Mundos existentes preservam os indicadores simulados; novos mundos usam a referência importada. O relatório de cobertura mostra quantos indicadores têm valores e quais entidades não têm polígonos. Dados reais e o fluxo com arquivos originais ainda não foram testados; teste automatizado usa somente dados sintéticos. `npm test` requer Python 3 para o teste do conversor.

## Versão 0.3.0 — núcleo de simulação experimental

Execute `npm install`, `npm start` e abra http://localhost:3000. Use `npm test` e `npm run check` para validar. Copie `.env.example` para `.env` se precisar configurar o servidor. O relógio roda no processo Node, não no navegador: mantenha o processo ativo. A migração 003 é aplicada automaticamente; faça backup antes de atualizar (pare o servidor e copie o banco SQLite e quaisquer arquivos WAL/SHM associados). Para restaurar, pare o servidor e restaure o conjunto de arquivos correspondente.

O ano avança quando o prazo real termina e pelo menos metade dos jogadores atualmente atribuídos respondeu; sem jogadores atribuídos o mundo não avança. A pausa congela o relógio. Decisões livres e declarações de guerra compartilham o limite de 12; uma declaração por país por ano. Países em guerra não podem entrar em outra. O administrador pode iniciar um conflito entre dois países sem jogador pela API `POST /api/worlds/:id/npc-war` com `source` e `target`. Isso não constitui um agente autônomo. A votação congela a lista de elegíveis na abertura, dura o prazo definido pelo administrador e exige mais da metade de todos os elegíveis em votos sim. Não votantes e abstenções não contribuem à aprovação. A aprovação encerra a guerra, sem alterar fronteiras automaticamente. A interface possui abas e atualização manual. Os textos de status internos e de IA ainda não são integralmente traduzidos.

IA opcional: configure `AI_BASE_URL` (HTTPS, endpoint compatível com chat completions), `AI_MODEL` e `AI_API_KEY`. Sem essas três configurações não há IA real. Uma tarefa periódica processa decisões; respostas inválidas e indicadores ausentes não são aplicados. Limite experimental de 2% por métrica por decisão; valores alterados são marcados como simulação. O teste da integração usa validação local; chamadas reais não foram verificadas. Não envie informações pessoais nos textos de partida. O provedor receberá o contexto do mundo e das decisões. Falhas podem exigir revisão manual; não existe interface de reprocessamento. Uma interrupção durante avaliação pode deixar decisões em estado evaluating; não há recuperação automática implementada.

Limitações: catálogo preliminar; bases históricas e fronteiras reais não incluídas; economia só possui estrutura de recursos e registro de acordos, sem entregas nem produção automática; política tem esquema de dados e decisões livres, sem motor de golpes, religião, colônias ou eventos. Guerras têm rodadas e regras, mas não resultados de batalhas, suprimentos, ocupações ou anexações. Não há NPC autônomo. Tratados comerciais são texto livre; não alteram estoques. Não há recuperação de senha, implantação pública, PostgreSQL, auditoria de segurança externa nem teste visual de navegador/celular. Não é uma versão 1.0. As decisões de arquitetura e regras acima são provisórias.
