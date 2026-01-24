# Modelo de Acesso ao ClickHouse

Este documento descreve o modelo de controle de acesso para o banco de dados ClickHouse na organização, garantindo que usuários tenham permissões apropriadas baseadas em suas funções e necessidades.

## Visão Geral
O ClickHouse é utilizado para analytics e armazenamento de dados de alta performance. O acesso é controlado através de roles que definem permissões granulares em bancos de dados, tabelas e operações.

## Roles Definidos
Os seguintes roles são utilizados para categorizar acessos:

### 1. readonly
- **Descrição**: Acesso somente leitura para consultas básicas.
- **Permissões**:
  - SELECT em tabelas públicas.
  - Acesso a bancos de dados de analytics.
- **Usuários Típicos**: Analistas de negócio, stakeholders não-técnicos.
- **Grupo Associado**: clickhouse-readonly@empresa.com

### 2. analytics_rw
- **Descrição**: Acesso de leitura e escrita para analytics avançados.
- **Permissões**:
  - SELECT, INSERT, UPDATE em tabelas de analytics.
  - Criação de tabelas temporárias.
  - Acesso a funções de agregação.
- **Usuários Típicos**: Cientistas de dados, analistas avançados.
- **Grupo Associado**: clickhouse-analytics@empresa.com

### 3. admin
- **Descrição**: Acesso administrativo completo.
- **Permissões**:
  - Todas as permissões, incluindo DDL (CREATE, DROP, ALTER).
  - Gerenciamento de usuários e roles.
  - Acesso a configurações do sistema.
- **Usuários Típicos**: Administradores de banco de dados, equipe de TI.
- **Grupo Associado**: clickhouse-admin@empresa.com

## Mapeamento de Grupos
O acesso é gerenciado através de grupos do Google Workspace ou similar:

| Grupo | Role | Descrição |
|-------|------|-----------|
| clickhouse-readonly@empresa.com | readonly | Acesso básico de leitura |
| clickhouse-analytics@empresa.com | analytics_rw | Acesso para analytics |
| clickhouse-admin@empresa.com | admin | Acesso administrativo |

## Processo de Sincronização
- **Ferramenta**: Script `sync_access.py` em `/scripts`.
- **Frequência**: Executado diariamente via cron ou pipeline CI/CD.
- **Fonte de Dados**: Arquivo JSON com grupos e membros (`sample_groups.json`).
- **Operação**:
  1. Carrega lista de grupos.
  2. Mapeia grupos para roles.
  3. Revoga acessos antigos.
  4. Concede novos acessos.

## Boas Práticas
- **Princípio do Menor Privilégio**: Usuários recebem apenas permissões necessárias.
- **Auditoria**: Logs de acesso são monitorados para detectar uso indevido.
- **Revisão Periódica**: Roles são revisados trimestralmente.
- **Segurança**: Credenciais são gerenciadas via LDAP ou OAuth.

## Implementação Técnica
### Criação de Roles
```sql
CREATE ROLE IF NOT EXISTS readonly;
CREATE ROLE IF NOT EXISTS analytics_rw;
CREATE ROLE IF NOT EXISTS admin;
```

### Concessão de Permissões
```sql
GRANT SELECT ON database.* TO readonly;
GRANT SELECT, INSERT ON analytics.* TO analytics_rw;
GRANT ALL ON *.* TO admin;
```

### Gerenciamento de Usuários
- Usuários são criados externamente (ex.: via LDAP).
- Roles são atribuídos via script de sincronização.

## Monitoramento e Compliance
- **Métricas**: Número de usuários por role, acessos por dia.
- **Alertas**: Notificações para acessos suspeitos.
- **Conformidade**: Alinhamento com políticas de segurança da organização.

Este modelo garante acesso seguro e eficiente ao ClickHouse, suportando as necessidades de analytics da organização.
