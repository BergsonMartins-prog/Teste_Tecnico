# Scripts de Sincronização de Acesso

Este repositório contém scripts para sincronização automática de acessos em sistemas como ClickHouse, baseado em grupos de usuários definidos em JSON.

## Arquivos

### sync_access.py
Script Python que sincroniza permissões de acesso no ClickHouse com base em grupos de usuários.

**Funcionalidades:**
- Mapeia e-mails de grupos para roles específicos (readonly, analytics_rw, admin).
- Cria roles necessários no ClickHouse.
- Concede e revoga permissões para usuários com base na membresia de grupos.
- Opera de forma idempotente, garantindo consistência.

**Uso:**
```bash
python sync_access.py
```

**Dependências:**
- Python 3.x
- Biblioteca `json` (incluída no Python padrão)

**Configuração:**
- Edite `ROLE_MAPPING` para ajustar mapeamentos de roles.
- O script usa um cliente mock do ClickHouse; para produção, substitua por uma biblioteca real como `clickhouse-driver`.

### sample_groups.json
Arquivo de exemplo contendo a estrutura de grupos de usuários.

**Estrutura:**
```json
{
  "groups": [
    {
      "email": "group-email@empresa.com",
      "members": ["user1@empresa.com", "user2@empresa.com"]
    }
  ]
}
```

- `email`: E-mail do grupo, usado para mapear roles.
- `members`: Lista de e-mails dos usuários membros do grupo.

**Uso:** Substitua por dados reais de grupos da sua organização.

## Como Usar
1. Configure `sample_groups.json` com seus grupos e membros.
2. Ajuste `ROLE_MAPPING` em `sync_access.py` se necessário.
3. Execute o script para sincronizar acessos.

## Notas
- Este script é um exemplo e usa prints para simular comandos ClickHouse.
- Para uso em produção, integre com APIs reais do ClickHouse e fontes de dados de usuários.
- Garanta permissões adequadas para executar alterações no banco de dados.
