# Atlas 0.6.0 — fechamento de pendências (beta)

Esta versão preserva as tabelas anteriores e acrescenta a migração 006. Não é uma versão 1.0 completa. O volume existente não deve ser removido.

## Entregas

- Convites públicos e privados por link (`#join` / `#key`), com confirmação de entrada após autenticação. Gerar um novo convite privado invalida a chave anterior; não remove participantes existentes. A chave fica no fragmento do endereço, não na URL enviada ao servidor.
- Recuperação por código aleatório de uso único, gerado enquanto autenticado e mediante senha atual. Somente o hash é persistido; redefinir revoga todas as sessões. Guarde o código fora do jogo. Não há envio por e-mail nem recuperação sem código previamente guardado.
- Histórico de participação com entrada, saída e retorno, sem restaurar automaticamente o acesso privado. Registros anteriores à instalação da migração só podem ser recuperados dos participantes existentes; não se inventa o histórico antigo.
- Orçamento simulado: o jogador escolhe taxas de receita/despesa (0–100% do PIB nominal disponível). Cada alteração usa uma decisão anual. O saldo e a dívida de jogo são registrados no avanço anual, sem modificar automaticamente o PIB. Dívida inicial de jogo zero, sem juros; não é dívida histórica. Não há orçamento quando o PIB nominal não foi importado.
- Eventos raros: quatro categorias selecionáveis, chance configurável; são alertas fictícios, não eventos históricos confirmados nem alterações econômicas automáticas.
- Rendição voluntária e controle territorial abstrato, com cor própria no mapa. A transferência permanente de controle exige aprovação e encerramento de votação de paz; a paz sem transferência restaura o controle anterior. Não é mudança geométrica de fronteira, nem anexação jurídica completa, nem ocupação tática. Países e atribuições permanecem no catálogo. As campanhas continuam sendo índices abstratos.
- Votação mostra contagem de sim/não/abstenções/ausentes, participantes que votaram, prazo e termos de eventual transferência. Não aplica transferência antes da aprovação.
- Importação COW: cruzamento de códigos ampliado (incluindo África, Coreia do Sul e Croácia; fonte COW State System Membership e https://www.jkarreth.net/countrycodes.html). Produção anual de ferro/aço (IRST, milhares de toneladas convertidos para toneladas) quando disponível. WDI/FAO: produção anual de cereais em toneladas métricas para 1962/2000 (https://data.worldbank.org/indicator/AG.PRD.CREL.MT). Estoque inicial de jogo zero, explicitamente distinto de estoque histórico. Importação só preenche recursos ausentes e não sobrescreve partidas em andamento; mundos ainda no ano inicial e ciclo zero podem receber novos recursos.
- Mapa: se o ano exato não existir ou não produzir entidades correspondentes, procura snapshots disponíveis dentro de cinco anos. Mostra o ano efetivo da fonte e marca a geometria como aproximação, não como fronteira exata da época. Não substitui mapas já importados. Fonte Cliopatria CC BY 4.0; detalhes em ATLAS-0.5.md.

## Testes

`npm run check` e `npm test`: 40 testes locais aprovados. Incluem recuperação e revogação de sessão, histórico, orçamento, votação territorial, categorias, dados e validação das fronteiras aproximadas. O teste Chromium foi tentado, mas bloqueado por `net::ERR_BLOCKED_BY_ADMINISTRATOR` no acesso ao localhost. A validação completa visual/móvel não foi feita. O ambiente local não resolve DNS de fontes externas, portanto a importação real desta atualização depende da rede no Railway.

## O que ainda falta para a especificação integral

Cobertura histórica completa e verificação territorial por entidade, séries anuais confiáveis para todos os indicadores, estoque histórico e consumo, energia/petróleo/água/minérios, preços/juros/orçamento completo, tecnologia/equipamentos/logística no motor de guerra, polígonos de ocupação, autonomia/resistência/independência e política externa de dependências, eventos históricos causais, recuperação por e-mail, tradução integral de códigos e explicações, privacidade configurável do voto, auditoria de segurança, teste visual e escala multiplayer. A integração de IA real precisa de `AI_BASE_URL`, `AI_MODEL`, `AI_API_KEY` configurados privadamente no servidor e testes com o provedor; sem isso, políticas livres ficam sem avaliação, não são simuladas como IA. Os mapas e dados públicos continuam aproximados e parciais. O banco SQLite continua com uma única réplica e backups recomendados. Não foram criadas credenciais externas nem contratado serviço pago nesta alteração.
