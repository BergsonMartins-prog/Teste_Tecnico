# Baseline de Configuração - Estação de Trabalho (Linux)

## Objetivo 
Este baseline de configuração destina-se a estações de trabalho Linux (Red Hat) utilizadas em ambientes corporativos. Ele abrange aspectos essenciais de segurança, desempenho e usabilidade, garantindo que estejam protegidas contra ameaças comuns, ao mesmo tempo em que proporcionam uma experiência de usuário eficiente.

## Escopo
Este documento aplica-se a todas as estações de trabalho Linux utilizadas por funcionários, contratados e terceiros dentro da organização.
## Requisitos de Configuração

### 1. Atualizações do Sistema
Manter o sistema operacional e todos os softwares instalados atualizados é crucial para a segurança e o desempenho da estação de trabalho. As atualizações devem ser aplicadas regularmente, incluindo patches de segurança e atualizações de software.
Configurações recomendadas:
- Verificar assinaturas digitais dos pacotes antes da instalação utilizando o `gpgcheck`. Para configurar: 
    - Edite o arquivo `/etc/yum.conf` 
    - Defina `gpgcheck=1` dentro da seção `[main]`.

- Habilitar atualizações  para o sistema operacional. Para configurar:
    - Utizilize o comando `yum update` regularmente para aplicar atualizações.
    - Também é necessário o uso do `yum --security update` para aplicar apenas atualizações de segurança.

- Remoção de softwares vulneráveis ou desnecessários (Caso algum desses softwares sejam necessários, uma avaliação de riscos é necessária para o uso). Para configurar:
    - Utilize o comando `yum remove <nome_do_pacote>` para desinstalar softwares que não são mais necessários ou que possuem vulnerabilidades conhecidas. Alguns exemplos:
        - `yum remove telnet`
        - `yum remove rsh-server`
        - `yum remove vsftpd`
        - `yum remove xinetd`
- Para validar se as atualizações estão funcionando:
    - Utilize o comando `yum check-update` para verificar se há atualizações pendentes.
    - Utilize o comando `rpm -qa --last | head -n 10` para listar os pacotes mais recentemente atualizados.

### 2. Boot loader
A proteção do *boot loader* pode previnir usuários não autorizados modificarem as opções de inicialização do sistema operacional.
Configurações recomendadas:
- Proteger o GRUB com senha. Para configurar:
    - Gere um hash de senha utilizando o comando `grub2-setpassword`.
    - Atualize a configuração do GRUB `sed -i s/root/bootuser/g /etc/grub.d/01_users`.
    - Recrie o arquivo de configuração do GRUB com o comando `grub2-mkconfig -o /boot/grub2/grub.cfg`.

- Também é necessário a proteção de arquivos críticos de configuração do GRUB. Para configurar permissões:
    - Defina permissões restritivas para os arquivos do GRUB utilizando o comando `chmod 600 /boot/grub2/grub.cfg`.
    - Remova todas as permissões de *others* e *group* com o comando `chmod og-rwx /etc/grub.conf`.
    - Remova todas as permissões de *others* e *group* recursivamente do diretório `/etc/grub.d/`(diretório que contém scripts usados para gerar o grub.cfg) com o comando `chmod -R og-rwx /etc/grub.d/`.
- Defina o proprietário dos arquivos do GRUB para o usuário root. Para configurar:
    - Utilize o comando `chown root:root /boot/grub2/grub.cfg`.
    - Utilize o comando `chown root:root /etc/grub.conf`.
    - Utilize o comando `chown root:root -R /etc/grub.d/`.
- Para validar se está funcionando:
    - Tente editar o arquivo `/boot/grub2/grub.cfg` como um usuário não root e verifique se o acesso é negado.
    - Tente modificar as opções de inicialização do GRUB durante o boot e verifique se a senha é solicitada.

### 3. Firewall
A configuração adequada do firewall é essencial para proteger a estação de trabalho contra acessos não autorizados e ataques de rede. Tais medidas ajudam a garantir que apenas o tráfego legítimo seja permitido, usaremos o firewalld como ferramenta principal.
Configurações recomendadas:
- Instalar e habilitar o firewalld. Para configurar:
    - Verifique se o firewalld está instalado com o comando `rpm -q firewalld`.
    - Caso não esteja instalado, utilize o comando `yum install firewalld` para instalar.
    - Rode o comando para verificar se NFTables está configurado como backend padrão: `grep -Psi -- 'FirewallBackend\h*=\h*nftables\b' /etc/firewalld/firewalld.conf`.
    - Configure o firewall para iniciar automaticamente com o sistema: `systemctl enable --now firewalld`.
    - Configure a zona padrão do firewall como `public` ou `drop`: `firewall-cmd --set-default-zone=public`.
    - Configure regras de firewall para permitir apenas o tráfego necessário. Exemplos:
        - Permitir SSH: `firewall-cmd --permanent --add-service=ssh`
        - Permitir HTTP: `firewall-cmd --permanent --add-service=http`
        - Permitir HTTPS: `firewall-cmd --permanent --add-service=https`
    - Após adicionar as regras, recarregue o firewall para aplicar as mudanças: `firewall-cmd --reload`.
- Para validar se está funcionando:
    - Utilize o comando `firewall-cmd --list-all` para verificar as regras ativas do firewall.
    - Teste o acesso aos serviços permitidos e bloqueados a partir de outra máquina na rede.
### 4. Criptografia de Disco
A criptografia de disco protege os dados armazenados na estação de trabalho contra acesso não autorizado,em caso de perda ou roubo do dispositivo.
Configurações recomendadas:
- Utilizar LUKS (Linux Unified Key Setup) para criptografia de disco. Para configurar:
    - Instale o pacote necessário: `yum install cryptsetup`.
    - Durante a instalação do sistema operacional, selecione a opção de criptografia de disco completo.
    - Configure partições criptografadas utilizando o comando `cryptsetup luksFormat /dev/nome_da_particao`.
    - Abra a partição criptografada com o comando `cryptsetup luksOpen /dev/nome_da_particao nome_logico`.
    - Monte a partição criptografada com o comando `mount /dev/mapper/nome_logico /ponto_de_montagem`.
É importante garantir que as chaves de criptografia sejam armazenadas de forma segura e que apenas usuários autorizados tenham acesso a elas.
- Para validar se está funcionando:
    - Reinicie a estação de trabalho e verifique se é solicitado a senha de criptografia durante o boot.
    - Utilize o comando `lsblk` para verificar se as partições estão montadas corretamente.

### 5. Bloqueio de Tela e Controle de Dispositivos(USB)
A configuração de bloqueio de tela automático e proteção por senha é essencial para garantir que a estação de trabalho permaneça segura quando não estiver em uso. Apesar de ser uma medida simples, ela previne o acesso não autorizado aos dados e recursos do sistema. O controle de dispositivos USB também é importante para evitar a introdução de malware ou a extração não autorizada de dados.
Configurações recomendadas:
- Habilitar o protetor de tela automaticamente quando o usuário estiver ocioso. Para confirgurar:
    - Crie um banco de dados local para configurações em todo o sistema no arquivo `etc/dconf/db/local.d/00-screensaver`
    - Adicione as seguintes linhas ao arquivo para um tempo de 180 segundos de ociosidade:
      - `[org/gnome/desktop/screensaver]`
      - `idle-activation-enabled=true`
      - `lock-enabled=true`
      - `lock-delay=uint32 180` 
    - Atualize os bancos de dados do sistema
      - `dconf update`
      
    - [!**AVISO** ] **Os usários devem sair e entrar antes que as configurações de todo o sistema entrem em vigor**
- Restringir o uso de dispositivos USB. Para configurar usaremos a ferramenta `usbguard`:
    - Instale o pacote necessário: `sudo dnf install usbguard`.
    - Escaneie todos os dispositivos USB atualmente conectados e gere uma política baseada no estado atual:
        - `sudo usbguard generate-policy > /etc/usbguard/rules.conf`
        > [**AVISO**] Conecte apenas dispositivos confiáveis antes de gerar a política.
    - Habilite e inicie o serviço usbguard:
        - `sudo systemctl enable --now usbguard`
- Para validar se está funcionando: 
    - Conecte um dispositivo USB não autorizado e verifique se ele é bloqueado.
    - Utilize o comando `usbguard list-devices` para listar os dispositivos USB conectados e seu status.


### 6. Autenticação, Senhas e PAM
A configuração adequada de autenticação e políticas de senha é crucial para garantir que apenas usuários autorizados possam acessar a estação de trabalho. O PAM (Pluggable Authentication Modules) é uma estrutura flexível que permite configurar métodos de autenticação e políticas de segurança. Ele oferece múltiplos esquemas de autenticação de baixo nível em uma interface de programação de aplicações de alto nível. 
Configurações recomendadas:
- Instale o pacote necessário: `yum install pam`.
    - Configure o hashing de senhas para usar o algortimo SHA-512. Para configirar edite o arquivo `/etc/pam.d/system-auth` e adicione ou modifique a seguinte linha:
         - `password sufficient pam_unix.so sha512 shadow  try_first_pass use_authtok`
    - Configure políticas de senha fortes no arquivo `/etc/security/pwquality.conf`. Exemplos:
         - `minlen = 12` (Define o comprimento mínimo da senha para 12 caracteres)
         - `dcredit = -1` (Exige pelo menos um dígito na senha)
         - `ucredit = -1` (Exige pelo menos uma letra maiúscula na senha)
         - `lcredit = -1` (Exige pelo menos uma letra minúscula na senha)
         - `ocredit = -1` (Exige pelo menos um caractere especial na senha)
    - Configure o PAM para bloquear contas apos multiplas tentativas de login falhadas. Edite o arquivo `/etc/pam.d/system-auth` e adicione a seguinte linha:
         - ```auth required pam_faillock.so preauth audit silent deny=5 unlock_time=900 fail```
         - `auth [default=die] pam_faillock.so authfail audit deny=5 unlock_time=900`
         - `account required pam_faillock.so`
    - Também é necessário configurar os históricos de senha para evitar a reutilização. Para configurar, edite o arquivo `pam_unix.so` ou `pam_pwhistory.so` e adicione as seguinte linhas:
        > Para o `pam_unix.so`:
        - `password sufficient pam_unix.so sha512 shadow try_first_pass use_authtok remember=5`
        > Para o `pam_pwhistory.so`:
        - `password required pam_pwhistory.so debug use_authtok remember=5`
- Para validar se está funcionando:
    - Tente criar uma senha que não atenda aos requisitos definidos e verifique se é rejeitada.
    - Tente fazer múltiplas tentativas de login falhadas e verifique se a conta é bloqueada após o número definido de tentativas.  

### 7. SELinux
Selinux (Security-Enhanced Linux) é uma implementação do Linux Kernel que pode ser usada para proteção de programas mal configurados ou malicioso. SELinux fornece a ideia de que todos os programas devem ser limitados em quais arquivos eles podem acessar e quais ações podem executar.
Configurações recomendadas:
- Configure o estado do SELinux para *enforcing* para que possa confinar processos potencialmente comprometidos.
    >  Altere no arquivo `etc/selinux/config`:
    - `SELINUX=enforcing`
- Garanta que o SELinux não esteja desabilitado no arquivo `/etc/default/grub`
    > Remova do arquivo
    - `selinux=0`
- Garanta que nenhum *Daemon* esteja sem confinamento pelo SELinux, em uma máquina saudável esse comando não deve retornar nada.
    - `ps -eZ | egrep "initrc" | egrep -vw "tr|ps|egrep|bash|awk" | tr ':' ' ' | awk '{ print $NF }'`
- Para validar se está funcionando:
    - Utilize o comando `sestatus` para verificar o status do SELinux.
    - Verifique os logs do SELinux em `/var/log/audit/audit.log` para identificar quaisquer violações de política.
### 8. OPENSSH
O protocolo SSH provê confidencialidade e integridade para dados trocados entre dois sistemas, bem como a autenticação do servidor através de chaves públicas criptografadas. Para isso é necessária algumas configurações para garantir a segurança.
Configurações recomendadas:
- Desative senhas vazias, isso garantirá que login remoto via *SSH* precisará de uma senha.
    > Dentro do arquivo `/etc/ssh/sshd_congif` insira esta diretiva:
    - `PermitEmptyPasswords no`
- Timeout por ociosidade, isso garantirá que o login de usuário será encerrado assim que o `ClinteAliveInterval` for atingido e também configurar o tempo de inatividade de sessões SSH.
    > Dentro do arquivo `/etc/ssh/sshd_config` insira estas diretivas:
    - `ClientAliveInterval 100`
    - `ClientAliveCountMax 0`
- Desative o login de root via SSH, isso garantirá que o usuário root não poderá se conectar remotamente via SSH.
    > Dentro do arquivo `/etc/ssh/sshd_config` insira esta diretiva:
    - `PermitRootLogin no`
- Apesar de ser algo trivial o uso de banners de aviso é uma boa prática de segurança, isso garantirá que usuários não autorizados sejam avisados sobre o uso indevido do sistema.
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

### 9. Backups
A realização de backups regulares é essencial para garantir a recuperação de dados em caso de falhas do sistema, ataques de malware ou erros humanos. Um plano de backup bem estruturado ajuda a minimizar a perda de dados e a garantir a continuidade dos negócios.
Configurações recomendadas:
- Usando o BorgBackup como exemplo de ferramenta de backup:
    - Instale o Borg Backup: `yum install borgbackup`.
    - Inicialize um repositório de backup: `borg init --encryption=repokey /caminho/para/repositorio`.
    - Crie um script de backup automatizado utilizando o Borg Backup. Exemplo de script:
        ```bash
        #!/bin/bash
        BACKUP_DIR="/caminho/para/repositorio"
        SOURCE_DIR="/caminho/para/diretorio_a_ser_backup"
        borg create --stats $BACKUP_DIR::'{now:%Y-%m-%d_%H-%M-%S}' $SOURCE_DIR
        borg prune -v --list $BACKUP_DIR --keep-daily=7 --keep-weekly=4 --keep-monthly=6

### 10. Monitoramento e Logs
- Configure o monitoramento de logs do sistema para detectar atividades suspeitas.
    - Utilize ferramentas como `auditd` ou soluções corporativas de gerenciamento de logs.
    - Configure regras de auditoria para monitorar eventos críticos, como login, logout, e alterações em arquivos sensíveis.
    - Centralize os logs em um servidor de log para facilitar a análise e investigação de incidentes.
    - Para configurar o `auditd`, instale o pacote: `yum install audit`.
    - Inicie e habilite o serviço auditd: `systemctl enable --now audit`
- Para validar se está funcionando:
    - Verifique os logs do sistema em `/var/log/audit/audit.log` para identificar quaisquer atividades suspeitas.
    - Utilize o comando `ausearch` para pesquisar eventos específicos nos logs de auditoria.

## 11. Navegação segura e Boas Práticas de Navegador
A configuração adequada do navegador é essencial para garantir uma navegação segura na internet e proteger a estação de trabalho contra ameaças online. Seguir boas práticas de segurança no navegador ajuda a minimizar os riscos associados à navegação na web.
Configurações recomendadas:
- Configure o navegador para maximizar a segurança durante a navegação na internet.
    - Desative o armazenamento de senhas no navegador.
    - Habilite a navegação segura e bloqueio de pop-ups.
    - Utilize extensões de segurança, como bloqueadores de anúncios e ferramentas anti-phishing.
    - Configure o navegador para limpar cookies e dados de navegação ao fechar.
    - DNS sobre HTTPS (DoH) deve ser habilitado para garantir que as consultas DNS sejam criptografadas.
- Para validar se está funcionando:
    - Verifique as configurações do navegador para garantir que as opções de segurança estejam habilitadas.
    - Teste a navegação em sites conhecidos por phishing ou malware para verificar se o navegador bloqueia o acesso.
    - Utilize ferramentas online para verificar se o DNS sobre HTTPS está ativo.

## Riscos e Trade-offs

A implementação das configurações de baseline descritas neste documento visa equilibrar segurança, desempenho e usabilidade. No entanto, é importante reconhecer os riscos associados e os trade-offs envolvidos em cada medida. Abaixo, destacamos os principais riscos e considerações para cada seção:

### 1. Atualizações do Sistema
- **Riscos**: Atualizações automáticas podem causar incompatibilidades com softwares específicos ou interrupções temporárias no serviço. Pacotes maliciosos disfarçados de atualizações (ataques de supply chain) representam um risco remoto, mas possível.
- **Trade-offs**: Embora as atualizações melhorem a segurança, elas podem exigir tempo de inatividade para aplicação e testes. A remoção de softwares desnecessários pode impactar funcionalidades existentes, exigindo avaliações de risco para softwares críticos.

### 2. Boot Loader
- **Riscos**: Configurações incorretas podem impedir o boot do sistema, levando a indisponibilidade. Senhas perdidas podem tornar o sistema inacessível.
- **Trade-offs**: A proteção adicional aumenta a segurança contra modificações não autorizadas, mas pode complicar a manutenção e recuperação de sistemas, exigindo procedimentos de backup e recuperação bem definidos.

### 3. Firewall
- **Riscos**: Regras excessivamente restritivas podem bloquear tráfego legítimo, causando interrupções em aplicações. Configurações incorretas podem criar vulnerabilidades.
- **Trade-offs**: O firewall melhora a proteção contra ataques de rede, mas pode afetar o desempenho de rede e requer manutenção contínua das regras para equilibrar segurança e funcionalidade.

### 4. Criptografia de Disco
- **Riscos**: Perda de chaves de criptografia pode tornar dados inacessíveis permanentemente. Ataques de força bruta ou vulnerabilidades em algoritmos de criptografia são possíveis, embora raros.
- **Trade-offs**: A criptografia protege dados contra acesso não autorizado, mas pode impactar o desempenho de I/O e aumentar o tempo de boot, além de complicar a recuperação de dados.

### 5. Bloqueio de Tela e Controle de Dispositivos USB
- **Riscos**: Usuários podem esquecer senhas, levando a bloqueios desnecessários. Controle USB rigoroso pode impedir o uso de dispositivos legítimos, afetando produtividade.
- **Trade-offs**: Essas medidas reduzem riscos de acesso não autorizado e introdução de malware, mas podem causar frustração ao usuário e exigir treinamentos para conformidade.

### 6. Autenticação, Senhas e PAM
- **Riscos**: Políticas de senha muito complexas podem levar a esquecimento e uso de senhas fracas. Bloqueios de conta podem causar negação de serviço para usuários legítimos.
- **Trade-offs**: Senhas fortes e bloqueios melhoram a segurança contra ataques de força bruta, mas podem reduzir a usabilidade e aumentar solicitações de suporte técnico.

### 7. SELinux
- **Riscos**: Políticas muito restritivas podem quebrar aplicações legítimas, causando falhas. Configurações incorretas podem gerar falsos positivos em logs, complicando a análise.
- **Trade-offs**: O SELinux fornece isolamento adicional contra exploits, mas pode exigir ajustes manuais para aplicações específicas, impactando o tempo de implementação.

### 8. OPENSSH
- **Riscos**: Restrições excessivas podem impedir acessos legítimos remotos. Algoritmos fracos ou configurações incorretas podem comprometer a segurança.
- **Trade-offs**: Configurações seguras reduzem riscos de acesso não autorizado via SSH, mas podem afetar a conveniência para administradores e exigir configurações adicionais para compatibilidade.

### 9. Backups
- **Riscos**: Backups inadequados ou comprometidos podem não proteger contra perdas de dados. Armazenamento inseguro de backups pode expor dados sensíveis.
- **Trade-offs**: Backups regulares garantem recuperação, mas consomem recursos de armazenamento e rede, além de exigir testes periódicos para validar a integridade.

### 10. Monitoramento e Logs
- **Riscos**: Logs excessivos podem impactar o desempenho e armazenamento. Falta de monitoramento pode deixar incidentes não detectados.
- **Trade-offs**: Monitoramento aprimora a detecção de ameaças, mas aumenta a complexidade de gerenciamento e pode gerar alertas falsos, exigindo tuning contínuo.

### 11. Navegação Segura e Boas Práticas de Navegador
- **Riscos**: Configurações muito restritivas podem bloquear sites legítimos. Dependência de extensões pode introduzir vulnerabilidades se não mantidas atualizadas.
- **Trade-offs**: Práticas seguras reduzem riscos de phishing e malware, mas podem afetar a experiência do usuário e exigir educação contínua sobre navegação segura.

Em resumo, as configurações de baseline devem ser implementadas de forma gradual, com testes em ambientes de desenvolvimento antes da produção. Recomenda-se uma abordagem de risco-based, onde os trade-offs são avaliados com base nas necessidades específicas da organização, priorizando medidas críticas e mitigando impactos na produtividade.
