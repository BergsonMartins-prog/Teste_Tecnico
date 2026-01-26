# Hardening básico para servidores Linux (V 1.0)
## Objetivo
Este runbook descreve as etapas essenciais para o hardening de sistemas Linux, especificamente para a distribuição Ubuntu 24.04 LTS. Ele abrange aspectos essenciais de segurança, desempenho e usabilidade, garantindo que estejam protegidos contra ameaças comuns, ao mesmo tempo em que proporcionam uma experiência de usuário eficiente.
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

### 3. Configuração de PAM e Políticas de Senha
Configurar o PAM (Pluggable Authentication Modules) para impor políticas de senha fortes e melhorar a segurança da autenticação.
Configurações recomendadas:
- Instalar libpam-pwquality: `sudo apt install libpam-pwquality`
- Editar `/etc/pam.d/common-password` para incluir regras de senha:
    - Adicionar ou modificar linha: `password requisite pam_pwquality.so retry=3 minlen=12 difok=3 ucredit=-1 lcredit=-1 dcredit=-1 ocredit=-1`
- Configurar expiração de senha em `/etc/login.defs`:
    - `PASS_MAX_DAYS 90`
    - `PASS_MIN_DAYS 1`
    - `PASS_WARN_AGE 7`
- Aplicar mudanças: `sudo pam-auth-update`
- Para validar: Testar mudança de senha com `passwd` e verificar se as regras são aplicadas; verificar `/etc/shadow` para expiração

### 4. OPENSSH
O protocolo SSH provê confidencialidade e integridade para dados trocados entre dois sistemas, bem como a autenticação do servidor através de chaves públicas criptografadas. Para isso são necessárias algumas configurações para garantir a segurança.
Configurações recomendadas:
- Desative senhas vazias, isso garantirá que o login remoto via *SSH* precisará de uma senha.
    > Dentro do arquivo `/etc/ssh/sshd_config` insira esta diretiva:
    - `PermitEmptyPasswords no`
- Timeout por ociosidade, isso garantirá que o login de usuário será encerrado assim que o `ClientAliveInterval` for atingido e também configurar o tempo de inatividade de sessões SSH.
    > Dentro do arquivo `/etc/ssh/sshd_config` insira estas diretivas:
    - `ClientAliveInterval 100`
    - `ClientAliveCountMax 0`
- Desative o login de root via SSH, isso garantirá que o usuário root não poderá se conectar remotamente via SSH.
    > Dentro do arquivo `/etc/ssh/sshd_config` insira esta diretiva:
    - `PermitRootLogin no`
- Apesar de ser algo trivial, o uso de banners de aviso é uma boa prática de segurança, isso garantirá que usuários não autorizados sejam avisados sobre o uso indevido do sistema.
    > Dentro do arquivo `/etc/ssh/sshd_config` insira estas diretivas:
    - `Banner /etc/issue.net`
- Restrinja os algoritmos de criptografia para conexões SSH, isso garantirá que apenas algoritmos fortes sejam utilizados para conexões SSH.
    > Dentro do arquivo `/etc/ssh/sshd_config` insira estas diretivas:
    - `MACs hmac-sha2-512,hmac-sha2-256`
- Para aplicar as mudanças, reinicie o serviço SSH:
    - `systemctl restart sshd`
- Para validar se está funcionando:
    - Tente conectar via SSH com uma senha vazia e verifique se o acesso é negado.
    - Deixe uma sessão SSH ociosa por mais de 100 segundos e verifique se a conexão é encerrada automaticamente.
    - Tente conectar como root via SSH e verifique se o acesso é negado.
    - Verifique se o banner de aviso é exibido ao conectar via SSH.
    - Utilize o comando `ssh -vvv user@host` para verificar os algoritmos de criptografia utilizados na conexão.

### 5. Fail2Ban
Fail2Ban é uma ferramenta de prevenção de intrusão que monitora arquivos de log em busca de atividades suspeitas, como tentativas repetidas de login falhadas, e bane temporariamente os endereços IP associados para proteger contra ataques de força bruta.
Configurações recomendadas:
- Instalar Fail2Ban: `sudo apt install fail2ban`
- Criar arquivo de configuração local: `sudo cp /etc/fail2ban/jail.conf /etc/fail2ban/jail.local`
- Editar `/etc/fail2ban/jail.local` para configurar jails:
    - Para SSH: Na seção [sshd], definir:
        - `enabled = true`
        - `port = ssh` (ou porta customizada)
        - `filter = sshd`
        - `logpath = /var/log/auth.log`
        - `maxretry = 3`
        - `bantime = 3600` (1 hora)
        - `findtime = 600` (10 minutos)
- Reiniciar Fail2Ban: `sudo systemctl restart fail2ban`
- Habilitar no boot: `sudo systemctl enable fail2ban`
- Para validar: 
    - Verificar status: `sudo fail2ban-client status`
    - Simular tentativas de login falhadas e verificar se o IP é banido: `sudo fail2ban-client status sshd`
    - Verificar logs: `sudo tail -f /var/log/fail2ban.log`

### 6. Firewall
Configurar UFW (Uncomplicated Firewall) para proteger o servidor.
Configurações recomendadas:
- Instalar UFW: `sudo apt install ufw`
- Habilitar UFW: `sudo ufw enable`
- Permitir SSH (ajustar porta): `sudo ufw allow 2222/tcp`
- Permitir outros serviços necessários: `sudo ufw allow 80/tcp`
- Definir política padrão: `sudo ufw default deny incoming`
- Para validar: `sudo ufw status`

### 7. Selinux
Selinux (Security-Enhanced Linux) é uma implementação do Linux Kernel que pode ser usada para proteção de programas mal configurados ou maliciosos. SELinux fornece a ideia de que todos os programas devem ser limitados em quais arquivos eles podem acessar e quais ações podem executar.
Configurações recomendadas:
- Configure o estado do SELinux para *enforcing* para que possa confinar processos potencialmente comprometidos.
    >  Altere no arquivo `etc/selinux/config`:
    - `SELINUX=enforcing`
- Garanta que o SELinux não esteja desabilitado no arquivo `/etc/default/grub`
    > Remova do arquivo
    - `selinux=0`
- Garanta que nenhum *daemon* esteja sem confinamento pelo SELinux, em uma máquina saudável esse comando não deve retornar nada.
    - `ps -eZ | egrep "initrc" | egrep -vw "tr|ps|egrep|bash|awk" | tr ':' ' ' | awk '{ print $NF }'`
- Para validar se está funcionando:
    - Utilize o comando `sestatus` para verificar o status do SELinux.
    - Verifique os logs do SELinux em `/var/log/audit/audit.log` para identificar quaisquer violações de política.

### 8. Auditoria e Logs
Configurar auditoria de sistema para detectar atividades suspeitas.
Configurações recomendadas:
- Instalar auditd: `sudo apt install auditd`
- Configurar regras básicas em `/etc/audit/rules.d/audit.rules`:
    - `-w /etc/passwd -p wa -k passwd_changes`
- Reiniciar auditd: `sudo systemctl restart auditd`
- Verificar logs: `sudo ausearch -k passwd_changes`
- Para validar: `sudo auditctl -l`

### 9. Configuração de NTP
Garantir sincronização de tempo para logs e segurança.
Configurações recomendadas:
- Instalar NTP: `sudo apt install ntp`
- Configurar servidores em `/etc/ntp.conf`:
    - `server ntp.ubuntu.com`
- Reiniciar NTP: `sudo systemctl restart ntp`
- Para validar: `timedatectl`

### 10. Desabilitação de Serviços Desnecessários
Remover ou desabilitar serviços não utilizados para reduzir superfície de ataque.
Configurações recomendadas:
- Listar serviços: `sudo systemctl list-units --type=service`
- Desabilitar exemplo: `sudo systemctl disable cups` (se não necessário)
- Para validar: Verificar status dos serviços

### 11. Configuração de Backups
A realização de backups regulares é essencial para garantir a recuperação de dados em caso de falhas do sistema, ataques de malware ou erros humanos. Um plano de backup bem estruturado ajuda a minimizar a perda de dados e a garantir a continuidade dos negócios.
Configurações recomendadas:
- Usando o BorgBackup como exemplo de ferramenta de backup:
    - Instale o Borg Backup: `sudo apt install borgbackup`.
    - Inicialize um repositório de backup: `borg init --encryption=repokey /caminho/para/repositorio`.
    - Crie um script de backup automatizado utilizando o Borg Backup. Exemplo de script:
        ```bash
        #!/bin/bash
        BACKUP_DIR="/caminho/para/repositório"
        SOURCE_DIR="/caminho/para/diretório_a_ser_backup"
        borg create --stats $BACKUP_DIR::'{now:%Y-%m-%d_%H-%M-%S}' $SOURCE_DIR
        borg prune -v --list $BACKUP_DIR --keep-daily=7 --keep-weekly=4 --keep-monthly=6

### 12. Monitoramento
Configurar monitoramento básico para detectar atividades suspeitas e garantir a integridade do sistema.
Configurações recomendadas:
- Instalar ferramentas essenciais de monitoramento: `sudo apt install htop netstat procps`
- Verificar processos ativos: `ps aux` (para listar todos os processos)
- Monitorar logs do sistema: `sudo tail -f /var/log/syslog`
- **Uso da ferramenta netstat para monitoramento de rede:**
  - Netstat é uma ferramenta fundamental para inspecionar conexões de rede, tabelas de roteamento e estatísticas de interface, ajudando a identificar portas abertas, conexões suspeitas e possíveis vulnerabilidades.
  - Comandos comuns:
    - Listar todas as conexões ativas: `netstat -tuln` (mostra portas TCP/UDP abertas e programas associados)
    - Verificar conexões estabelecidas: `netstat -antp` (inclui processos associados, útil para detectar conexões não autorizadas)
    - Monitorar estatísticas de interface: `netstat -i` (exibe estatísticas de pacotes enviados/recebidos)
    - Verificar tabelas de roteamento: `netstat -r` (mostra rotas de rede configuradas)
  - Para hardening: Use `netstat` regularmente para verificar se apenas portas necessárias estão abertas e se não há conexões estranhas (ex.: LISTENING em portas não autorizadas).
- Para validar: 
  - Executar `netstat -tuln` e verificar se apenas portas essenciais (como 22 para SSH, se configurado) estão abertas.
  - Comparar saída com baseline de conexões esperadas.
  - Integrar em scripts de monitoramento automatizado para alertas em mudanças inesperadas.