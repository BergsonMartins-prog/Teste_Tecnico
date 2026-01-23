# Hardening básico para servidores Linux (V 1.0)
## Objetivo
Este runbook descreve as etapas essenciais para o hardening de sistemas Linux, especificamente para a distribuição Ubuntu 24.04 LTS. Ele abrange aspectos essenciais de segurança, desempenho e usabilidade, garantindo que estejam protegidas contra ameaças comuns, ao mesmo tempo em que proporcionam uma experiência de usuário eficiente.
## Escopo
Este documento aplica-se a todos os servidores Linux Ubuntu 24.04 LTS utilizados em ambientes corporativos, incluindo servidores físicos e virtuais.
## Requisitos de Configuração

### 1. Atualizações do Sistema
Manter o sistema operacional e todos os softwares instalados atualizados é crucial para a segurança. As atualizações devem ser aplicadas regularmente.
Configurações recomendadas:
- Habilitar atualizações automáticas. Para configurar:
    - Instalar o unattended-upgrades: `sudo apt install unattended-upgrades`
    - Configurar: `sudo dpkg-reconfigure unattended-upgrades`
- Aplicar atualizações manuais: `sudo apt update && sudo apt upgrade`
- Remover pacotes desnecessários: `sudo apt autoremove`
- Para validar: `sudo apt list --upgradable` (deve estar vazio após atualização)

### 2. Gerenciamento de Usuários e Grupos
Configurar usuários e grupos de forma segura para prevenir acessos não autorizados.
Configurações recomendadas:
- Desabilitar login de root via SSH. Edite `/etc/ssh/sshd_config`:
    - `PermitRootLogin no`
- Criar usuários com senhas fortes: `sudo useradd -m -s /bin/bash username`
- Configurar sudo para usuários específicos: `sudo usermod -aG sudo username`
- Remover usuários desnecessários: `sudo userdel username`
- Para validar: `sudo cat /etc/passwd` e verificar usuários

### 3. Configuração do SSH
Proteger o acesso remoto via SSH.
Configurações recomendadas:
- Alterar porta padrão (ex.: 2222): Em `/etc/ssh/sshd_config`:
    - `Port 2222`
- Desabilitar autenticação por senha: `PasswordAuthentication no`
- Usar chaves SSH: Gerar chaves e copiar para servidor.
- Configurar timeout: `ClientAliveInterval 300`
- Reiniciar SSH: `sudo systemctl restart ssh`
- Para validar: `sudo sshd -t` (verificar configuração)

### 4. Firewall
Configurar UFW (Uncomplicated Firewall) para proteger o servidor.
Configurações recomendadas:
- Instalar UFW: `sudo apt install ufw`
- Habilitar UFW: `sudo ufw enable`
- Permitir SSH (ajustar porta): `sudo ufw allow 2222/tcp`
- Permitir outros serviços necessários: `sudo ufw allow 80/tcp`
- Definir política padrão: `sudo ufw default deny incoming`
- Para validar: `sudo ufw status`

### 5. SELinux ou AppArmor
Para Ubuntu, usar AppArmor para controle de acesso obrigatório.
Configurações recomendadas:
- Verificar status: `sudo apparmor_status`
- Manter perfis ativos para serviços críticos.
- Para validar: `sudo aa-status`

### 6. Auditoria e Logs
Configurar auditoria de sistema para detectar atividades suspeitas.
Configurações recomendadas:
- Instalar auditd: `sudo apt install auditd`
- Configurar regras básicas em `/etc/audit/rules.d/audit.rules`:
    - `-w /etc/passwd -p wa -k passwd_changes`
- Reiniciar auditd: `sudo systemctl restart auditd`
- Verificar logs: `sudo ausearch -k passwd_changes`
- Para validar: `sudo auditctl -l`

### 7. Configuração de NTP
Garantir sincronização de tempo para logs e segurança.
Configurações recomendadas:
- Instalar NTP: `sudo apt install ntp`
- Configurar servidores em `/etc/ntp.conf`:
    - `server ntp.ubuntu.com`
- Reiniciar NTP: `sudo systemctl restart ntp`
- Para validar: `timedatectl`

### 8. Desabilitação de Serviços Desnecessários
Remover ou desabilitar serviços não utilizados para reduzir superfície de ataque.
Configurações recomendadas:
- Listar serviços: `sudo systemctl list-units --type=service`
- Desabilitar exemplo: `sudo systemctl disable cups` (se não necessário)
- Para validar: Verificar status dos serviços

### 9. Configuração de Backups
Implementar backups regulares.
Configurações recomendadas:
- Usar rsync ou ferramentas como BorgBackup.
- Exemplo: `rsync -av /caminho/origem /caminho/destino`
- Automatizar com cron.
- Para validar: Testar restauração

### 10. Monitoramento
Configurar monitoramento básico.
Configurações recomendadas:
- Instalar ferramentas como htop ou netstat.
- Verificar processos: `ps aux`
- Monitorar logs: `sudo tail -f /var/log/syslog`
- Para validar: Executar comandos de monitoramento