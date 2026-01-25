# Teste Técnico — Segurança da Informação

**Driva**

## Objetivo do teste

Este teste tem como objetivo avaliar sua capacidade de **ajudar a construir a área de Segurança da Informação da Driva**, atuando de forma **generalista**, prática e pragmática.

Não buscamos um especialista ultra focado em uma única disciplina. Buscamos alguém que:

- Entenda bem fundamentos de TI, Segurança e Governança
- Consiga **executar**, **documentar** e **estruturar processos**
- Saiba usar IA como apoio, mas tenha **pensamento crítico**
- Consiga equilibrar segurança, velocidade e realidade de negócio

---

## Informações gerais

- **Formato**: assíncrono
- **Tempo estimado**: 6 a 10 horas
- **Prazo de entrega**: 3 a 5 dias corridos
- **IA pode ser utilizada** (ex.: ChatGPT, Copilot, Claude, etc.)
- **Não é necessário executar nada em ambiente real da Driva**

### Forma de entrega

- Um **repositório Git** (GitHub/GitLab) **ou** um `.zip`
- Estrutura sugerida:

```
/
├── docs/
├── runbooks/
├── scripts/
├── assets/
└── FINAL.md
```

### Regras importantes

- Não utilize dados sensíveis reais
- Não envie phishing real para terceiros
- Tudo pode ser simulado (mock, exemplos, JSON, prints)
- Clareza > complexidade

---

## Cenário

Você acabou de entrar na Driva para ajudar a montar a área de Segurança da Informação.

Contexto atual (simplificado):

- Google Workspace é a identidade principal (usuários e grupos)
- Ambientes Linux hospedam serviços internos
- ClickHouse é usado como banco de dados, com usuários locais
- A empresa está crescendo e precisa de **controles mínimos bem feitos**, sem burocracia excessiva

---

## Parte 1 — TI / Configuração de Máquinas (20%)

### Tarefa

Crie um **baseline de configuração** para uma máquina de trabalho corporativa.

Você pode escolher **Windows ou Linux** (informe qual escolheu).

### O que esperamos

- Checklist de configuração e hardening básico
- Considerar:
  - Atualizações
  - Criptografia
  - Firewall
  - Bloqueio de tela
  - Senhas / biometria
  - Backup
  - SSH / chaves
- Navegador e boas práticas
- Um **runbook** claro: como configurar e validar em até 30 minutos
- Uma seção de **riscos e trade-offs**

### Entregáveis

- `runbooks/workstation_baseline.md`
- Scripts opcionais em `/scripts`

---

## Parte 2 — Governança e Políticas (25%)

### Tarefa

Criar um **MVP de Governança de Segurança** para os primeiros 90 dias.

### Políticas obrigatórias

Crie **3 políticas curtas e objetivas**:

1. **Controle de Acessos e Privilégios**
2. **Gestão de Incidentes de Segurança**
3. **Uso Aceitável e Dispositivos Corporativos**

As políticas devem ser:

- Claras
- Práticas
- Escritas para pessoas não técnicas

### Além das políticas

- Defina:
  - Owner
  - Frequência de revisão
  - Versionamento
  - Comunicação interna
  - Evidências mínimas
- Crie um **mapa simples**: > Política → Controles → Evidência

### Entregáveis

- `docs/security_mvp_90d.md`
- `docs/policies/*.md`
- `docs/policy_lifecycle.md`

---

## Parte 3 — Cyber Security (30%)

### 3A — Hardening Linux (15%)

Escolha uma distro comum (ex.: Ubuntu Server).

Crie um guia de **hardening básico** para um servidor interno.

#### Deve cobrir

- Atualizações e patching
- SSH seguro (sem root, chaves, etc.)
- Firewall
- Logs e auditoria
- Usuários e permissões
- Backup (conceito + exemplo)
- Como validar se está seguro

### Entregável

- `runbooks/linux_hardening.md`

---

### 3B — Simulação de Phishing (15%)

Crie um **plano de simulação de phishing educativo**, sem risco real.

#### O que esperamos

- Objetivo da campanha
- Público-alvo
- Exemplo do e-mail de phishing (educacional)
- Landing page fake (HTML local ou formulário mock)
- Métricas (ex.: taxa de clique)
- Plano de ética e segurança:
- Sem coleta de senha real
- Comunicação pós-campanha
- Treinamento e conscientização

### Entregáveis

- `docs/phishing_simulation_plan.md`
- `assets/phishing_email.txt`
- `assets/landing_mock.html` (opcional)

---

## Parte 4 — Controle de Acessos (ClickHouse + Google Workspace) (25%)

### Tarefa

Propor e demonstrar um **modelo de controle de acesso ao ClickHouse** baseado em **grupos do Google Workspace**, usando **script**.

A API real pode ser mockada.

### O que esperamos

- Modelo RBAC:
- Roles (ex.: readonly, analytics_rw, admin)
- Mapeamento: Grupo → Role
- Script que:
  - Leia grupos (API real ou `groups.json`)
  - Crie roles
  - Conceda e revogue acessos
  - Seja **idempotente**
- Runbook de operação e auditoria

### Entregáveis

- `docs/clickhouse_access_model.md`
- `scripts/sync_access.py` (ou bash)
- `scripts/sample_groups.json`
- `scripts/README.md`

---

## FINAL.md — Reflexão obrigatória

Crie um arquivo `FINAL.md` respondendo:

1. Quais **3 riscos de segurança** você atacaria nas primeiras 2 semanas?
2. O que você implementaria em **30 dias** com maior redução de risco e menor esforço?
3. O que você deixaria para depois? Por quê?
4. Onde você usou **IA** neste teste?

- O que foi gerado
- O que você revisou ou ajustou manualmente

---

## Critérios de Avaliação

- Clareza e pragmatismo
- Qualidade técnica
- Capacidade de execução
- Governança sem burocracia
- Segurança e ética
- Organização e comunicação

---
