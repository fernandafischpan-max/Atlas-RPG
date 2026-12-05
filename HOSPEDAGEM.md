# ATLAS 0.4.1 — hospedagem de beta privado

1. Extraia o ZIP. Crie um repositório privado no GitHub e envie o conteúdo da pasta geopolitica (incluindo Dockerfile e railway.toml). Não envie .env, backups ou bancos de dados.
2. Em https://railway.com/, crie um projeto a partir desse repositório. Confira os custos antes de contratar. Mantenha uma única réplica e desative o modo de suspensão por inatividade para manter o relógio ativo.
3. Adicione um volume persistente ao serviço com caminho /var/lib/atlas. O banco será criado nesse volume. Não apague o volume ao atualizar o código.
4. Em Settings / Networking / Public Networking, gere o domínio público. O aplicativo usa automaticamente RAILWAY_PUBLIC_DOMAIN para configurar HTTPS e RAILWAY_VOLUME_MOUNT_PATH para o banco. Se necessário, configure APP_ORIGIN com a URL HTTPS exata, sem barra final. Não configure PORT manualmente se o Railway já fornece a variável.
5. Faça o deploy. Confira logs, status e https://SEU-DOMINIO/healthz (deve responder {"ok":true}). Abra a página principal, crie duas contas de teste, uma partida privada e verifique acesso por chave e atribuição de países. Reinicie o serviço e confirme persistência.
6. Configure backups do volume na plataforma e mantenha cópias protegidas fora do serviço. Para exportar SQLite no terminal do serviço: node scripts/backup.mjs /var/lib/atlas/game.sqlite /var/lib/atlas/backups/game-AAAAMMDD.sqlite (use um nome novo).
7. Opcional: configure AI_BASE_URL, AI_MODEL e AI_API_KEY nas variáveis secretas do serviço. A IA não foi validada com provedor real; não exponha chaves no repositório.

Limitações: versão beta, não auditada para produção pública; dados históricos e mapas ainda incompletos. SQLite exige uma única réplica; o rate limit existente é compartilhado por IP de proxy quando a plataforma não preserva o endereço de origem no socket. Não confiar cegamente em cabeçalhos de IP fornecidos pelo cliente. Docker e deploy remoto não foram executados neste ambiente. Testes locais de configuração, HTTPS lógico, cookies e healthcheck passaram. Não há domínio contratado nem serviço publicado.
