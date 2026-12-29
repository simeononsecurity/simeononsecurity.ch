---
title: "Cópia de segurança e restauro do Headscale num servidor de substituição"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Faça uma cópia do Headscale com SQLite, restaure-a num anfitrião isolado e teste as ligações, o DNS e as rotas."
genre: ["Segurança de Redes", "Alojamento Próprio"]
tags: ["Headscale", "SQLite", "recuperação de desastres", "encaminhamento de sub-redes"]
cover: "/img/cover/headscale-backup-restore-drill.webp"
coverAlt: "Dois chassis de servidor e uma cópia protegida da base de dados em trânsito para o chassis de substituição."
coverCaption: ""
---

O seu servidor Headscale falha. Os dispositivos registados voltam a ligar-se depois de transferir a cópia de segurança do SQLite para outro servidor? Restaure em conjunto a base de dados, a configuração e as chaves do servidor. Em seguida, reative o URL de controlo original no servidor de substituição isolado e verifique os dispositivos com base nos resultados de referência.

Este exercício de cópia de segurança e restauro do Headscale dá-lhe um tempo de recuperação, uma lista de verificações superadas pelo servidor de substituição e um resultado do regresso ao servidor original. Use dados de laboratório e clientes de laboratório registados de antemão para manter o exercício fora da sua tailnet de produção.

## Prepare o exercício de recuperação

Use dois servidores Linux ou máquinas virtuais com a mesma versão do Headscale, um nome de servidor de controlo reservado ao laboratório e um certificado TLS de confiança para esse nome. Se pretender preservar a propriedade numérica dos ficheiros, use os mesmos identificadores de utilizador e grupo do serviço nos dois servidores. Registe a versão e o tipo de instalação. Os comandos abaixo pressupõem um pacote Linux padrão com systemd. Se usar contentores, pare o contentor do Headscale e faça uma cópia da configuração e dos dados montados no servidor. [Requisitos de instalação do Headscale](https://headscale.net/stable/setup/requirements/)

Mantenha os dois servidores, os clientes, o router de sub-rede e o serviço de teste num laboratório isolado. Coloque o serviço de teste numa sub-rede a que os clientes não tenham acesso direto. Restrinja o acesso a infraestruturas externas. Use um retransmissor de laboratório se a topologia precisar de um. Registe primeiro os dois clientes de teste e o router de sub-rede no servidor de origem. Mantenha intacto o estado local do Tailscale nesses dispositivos durante todo o exercício.

Antes de parar o servidor de origem, registe o **identificador e o endereço IP na tailnet** de cada nó, o nome MagicDNS de um nó par e uma rota de sub-rede aprovada. Confirme que um cliente chega ao serviço em escuta e que o acesso do outro é recusado. A partir do cliente sem autorização, confirme que funciona um teste separado permitido ao mesmo servidor de aplicação através do router, como um pedido a uma segunda porta. Repita os três testes após a mudança e o regresso.

## Salvaguarde o SQLite e a identidade do servidor

Mantenha juntos os **componentes da mesma cópia de segurança**. Localize os caminhos na configuração da instalação em funcionamento antes de criar o arquivo.

| O que incluir | O que verificar |
|---|---|
| SQLite e diretório de dados | O caminho configurado da base de dados, os ficheiros de diário, se existirem, e a chave Noise. Inclua a chave do retransmissor integrado se estiver ativo. |
| Configuração e política | Inclua a política se estiver num ficheiro e o eventual ficheiro de registos DNS adicionais. Se a política estiver na base de dados, é copiada com o SQLite. Guarde em separado os ficheiros referenciados fora dos diretórios padrão. |
| Dependências do ponto de acesso | Guarde a configuração do proxy inverso, os elementos TLS de confiança ou o procedimento de emissão e o registo DNS do laboratório. Documente os ajustes específicos do serviço, as regras da firewall e quem gere cada dependência. |

As [instruções de cópia de segurança do Headscale](https://headscale.net/stable/setup/upgrade/) indicam que deve parar o serviço e copiar os dois diretórios padrão. Pare também qualquer outro processo que escreva na base de dados. No modo de registo prévio à escrita (WAL) do SQLite, uma alteração confirmada ainda pode estar no WAL. Guarde qualquer ficheiro WAL remanescente junto à base de dados correspondente. [Registo prévio à escrita no SQLite](https://sqlite.org/wal.html)

No servidor de origem, use uma conta com acesso a sudo. Estes comandos criam um diretório privado e arquivam os caminhos padrão. Se um caminho da cópia for uma ligação simbólica, guarde também o destino. Os comandos de cópia de segurança param ao primeiro erro. Se falharem depois de parar o Headscale, investigue o erro e volte a iniciar o servidor de origem antes de reagendar o exercício.

```bash
(
  set -e
  umask 077
  backup_dir=$(mktemp -d)
  printf '%s\n' "$backup_dir"
  sudo systemctl stop headscale
  sudo tar --numeric-owner -C / -cpf - etc/headscale var/lib/headscale \
    > "$backup_dir/headscale.tar"
  cd "$backup_dir"
  sha256sum headscale.tar > headscale.tar.sha256
  tar -tf headscale.tar
)
```

Compare a listagem do arquivo com o inventário. Guarde o arquivo, a soma de verificação e as dependências separadas fora do servidor, num espaço de armazenamento cifrado com acesso restrito. Uma soma de verificação deteta alterações acidentais quando a compara com uma cópia de confiança. O arquivo contém chaves privadas e pode conter credenciais. Mantenha o servidor de origem parado durante a mudança e preserve o seu estado original para poder regressar a ele.

## Restaure no servidor de substituição

Inicie o cronómetro de recuperação quando declarar o servidor de origem indisponível. Inclua no tempo medido a obtenção do arquivo e a preparação do servidor de substituição, se ocorrerem após esse momento. Registe se o servidor de substituição já estava preparado.

1. Copie o conjunto da cópia de segurança para um diretório privado no servidor de substituição isolado. Instale a mesma versão do Headscale. Uma atualização do Headscale pode migrar a base de dados. Agende a mudança de versão como um exercício separado. [Ordem de atualização do Headscale](https://headscale.net/stable/setup/upgrade/)
2. Pare o Headscale no servidor de substituição. Mova para outro local os diretórios iniciais `/etc/headscale` e `/var/lib/headscale`, se existirem. Restaure em diretórios vazios para impedir que ficheiros antigos da base de dados ou do diário se misturem com os restaurados.
3. No servidor de substituição, execute os comandos seguintes a partir do diretório privado que contém a cópia de segurança. A extração só ocorre se a verificação da soma for bem-sucedida.

   ```bash
   sha256sum -c headscale.tar.sha256 &&
     sudo tar --numeric-owner -C / -xpf headscale.tar
   ```

4. Restaure as dependências externas. Confirme a propriedade e as permissões com a conta do serviço no servidor de substituição, incluindo o acesso de escrita ao diretório do SQLite. Confirme que as chaves e a política configuradas existem. O [guia de configuração do Headscale](https://headscale.net/stable/ref/configuration/) mostra como localizar as definições correspondentes à versão. Com o Headscale parado, copie o diretório restaurado da base de dados para um local separado com acesso de escrita e execute `PRAGMA quick_check;` na cópia com a interface de linha de comandos do SQLite. O resultado esperado é `ok`.
5. Aponte o **registo DNS de controlo reservado ao laboratório** para o servidor de substituição. Mantenha a mesma `server_url` e mantenha o servidor de origem fora do ponto de acesso. Aguarde que as respostas DNS em cache expirem no laboratório.
6. No servidor de substituição, valide a configuração e inicie o Headscale. Pare e investigue o erro se algum dos comandos falhar.

   ```bash
   sudo headscale configtest &&
     sudo systemctl start headscale
   ```

7. Confirme, a partir dos clientes, que o nome de servidor de controlo os encaminha para o servidor de substituição e que o certificado TLS é de confiança. Em seguida, consulte os registos do servidor de substituição e as listas de nós e rotas. A verificação da integridade da base de dados e estes comandos no servidor dão uma primeira indicação. Os testes a partir dos clientes determinam se a rede restaurada funciona.

   ```bash
   sudo journalctl -u headscale -n 50 --no-pager
   sudo headscale nodes list
   sudo headscale nodes list-routes
   ```

## Verifique as religações, o DNS, as rotas e a política

Use os dois clientes já registados. Se precisar de forçar novas sessões, reinicie os serviços Tailscale nesses clientes sem terminar sessão nem voltar a registá-los. Registe as ações necessárias nos clientes. O tráfego anterior entre nós e a política anterior podem continuar ativos durante uma falha do servidor de controlo porque os clientes guardam o estado da rede em cache. Confirme novas sessões de controlo no servidor de substituição antes de contar as religações. [Comportamento do Tailscale quando o servidor de coordenação está indisponível](https://tailscale.com/docs/reference/coordination-server-down)

| Verificação | Evidências a registar |
|---|---|
| **Religação** | O servidor de substituição mostra atividade recente dos clientes. Compare os identificadores e os endereços IP originais dos nós. Registe quantos clientes voltaram a ligar-se em relação ao total e se algum teve de iniciar sessão novamente. |
| **DNS** | Execute `getent ahostsv4` com o nome MagicDNS completo do nó par a partir de um cliente Linux. Compare a resposta com o endereço IP registado para esse nó. Se usar DNS dividido ou registos adicionais, consulte um exemplo de cada tipo usado. [DNS no Headscale](https://headscale.net/stable/ref/dns/) |
| **Rota de sub-rede** | Compare os prefixos aprovados e os efetivamente servidos com `headscale nodes list-routes`. A partir do cliente autorizado, envie um pedido à aplicação atrás do router e verifique o corpo da resposta. Os clientes Linux precisam de ter a aceitação de rotas ativa. [Rotas de sub-rede no Headscale](https://headscale.net/stable/ref/routes/) |
| **Política de acesso** | Abra uma nova ligação de cada cliente ao mesmo serviço em escuta. O pedido autorizado deve ter êxito e o pedido bloqueado deve falhar dentro do tempo de espera escolhido. Confirme a rota do cliente sem autorização e faça outro teste permitido antes de atribuir a falha à política. [Política de acesso no Headscale](https://headscale.net/stable/ref/policy/) |

Para verificar um serviço, use um URL de teste atrás do router com uma resposta conhecida. Substitua o endereço e a porta do exemplo pelos valores do laboratório. Execute o comando em cada cliente e registe o resultado. O fim do tempo de espera, por si só, não identifica a causa.

```bash
curl --fail --silent --show-error --max-time 5 http://192.0.2.10:8080/health
```

Pare o cronómetro de recuperação depois de superar todas as verificações obrigatórias. Registe a data e hora do arquivo e a última alteração conhecida no servidor de origem. Reveja o que ocorreu depois da cópia, sobretudo a remoção de nós, os novos registos, as aprovações de rotas, as alterações à política e as rotações de chaves. Aplique as correções necessárias antes de expor qualquer serviço de produção restaurado.

## Regresse ao servidor original

Inicie um cronómetro separado quando decidir regressar ao servidor original. Pare o servidor de substituição e retire-o do ponto de acesso do laboratório. Volte a apontar o registo DNS ou o destino do proxy para o servidor original e inicie o serviço original com os dados preservados. Aguarde a expiração das respostas DNS do ponto de acesso guardadas em cache. Confirme novas sessões de controlo na instância original e repita os testes de DNS, rotas e política antes de parar o cronómetro de regresso.

Se o servidor original já não existir, voltar a apontar-lhe o registo DNS não recupera o serviço. Use outro servidor limpo, a cópia de segurança guardada e uma versão correspondente do software. Se o servidor de substituição tiver aceitado alterações depois da mudança, reconcilie-as antes de voltar atrás. Mantenha um só servidor a atender o ponto de acesso de controlo durante a transição.

## Registe o resultado do exercício

A 29 de dezembro de 2026, realizei o exercício com Headscale v0.29.9, SQLite e Tailscale v1.106.6. Usei espaços de nomes de rede e diretórios de dados separados para as instâncias original e de substituição numa única máquina virtual Linux sem ligação externa. Um endereço IP flutuante manteve o mesmo URL de controlo HTTP. Reiniciei o Tailscale nos nós registados sem alterar o seu estado local.

| Verificação | Resultado observado |
|---|---|
| Religação dos clientes | Voltaram a ligar-se 3 de 3 nós nos dois sentidos. Os dois clientes e o router de sub-rede mantiveram os identificadores dos nós e os endereços IP na tailnet, sem voltar a iniciar sessão. |
| MagicDNS | Após o restauro e o regresso, ambos os clientes resolveram o nome MagicDNS completo do router para o endereço IP original na tailnet. |
| Rota de sub-rede | O prefixo restaurado continuou aprovado e em serviço. O cliente autorizado acedeu à aplicação atrás do router após as duas mudanças. |
| Política de acesso | Após as duas mudanças, o cliente sem autorização atingiu o limite de tempo na porta restrita e acedeu a uma porta permitida no mesmo servidor de aplicação. |
| Tempo de recuperação | **36,01 segundos** desde a declaração da interrupção até passar todas as verificações na instância de substituição. A soma de verificação do arquivo e a integridade do SQLite também foram confirmadas. |
| Resultado do regresso | **72,12 segundos** para regressar à instância original e passar as mesmas verificações. |

Os tempos provêm de uma única execução completa, com a instância de substituição já preparada e um arquivo local. Um limite de tempo mais curto no laboratório interrompeu uma execução anterior durante os testes TCP através do router. No laboratório, consultei diretamente o MagicDNS. A integração com o resolvedor do sistema, as alterações ao DNS do ponto de acesso, o TLS e o reencaminhamento por retransmissor exigem verificações separadas.

Guarde os tempos de recuperação e de regresso com o inventário da cópia de segurança e os resultados dos testes. Use as mesmas verificações no próximo exercício para comparar tempos e identificar cenários que deixaram de estar cobertos. Se estiver a decidir quem deve gerir o plano de controlo, consulte a [comparação entre Tailscale e Headscale](/articles/tailscale-vs-headscale-comparison-guide/).
