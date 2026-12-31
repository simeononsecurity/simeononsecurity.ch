---
title: "Tailscale em comparação com Headscale"
date: 2026-05-24
lastmod: 2026-12-31
toc: true
draft: false
description: "Compare o Tailscale e o Headscale quanto ao alojamento, à gestão de identidades, às funcionalidades, aos custos, à operação e ao suporte para escolher uma VPN em malha WireGuard adequada às suas necessidades."
genre: ["VPN", "Segurança de Redes", "Alojamento Próprio", "WireGuard", "Confiança Zero", "Redes em Malha", "Código Aberto", "Infraestrutura na Nuvem", "Acesso Remoto", "Gestão de Redes"]
tags: ["tailscale em comparação com headscale", "headscale em comparação com tailscale", "vpn com alojamento próprio", "vpn wireguard", "vpn em malha", "redes de confiança zero", "alternativa ao tailscale", "configuração do headscale", "comparação de vpns", "vpn de código aberto", "preços do tailscale", "funcionalidades do headscale", "malha wireguard", "rede privada", "desempenho de vpn", "funcionalidades do tailscale", "instalação do headscale", "redes em malha", "acesso remoto seguro", "segurança de vpn", "coordenação de rede", "tailnet", "implementação de vpn", "vpn empresarial", "vpn para laboratório doméstico", "redes com alojamento próprio", "custo do tailscale", "headscale com docker", "gestão de vpn", "servidor de coordenação wireguard"]
cover: "/img/cover/tailscale-vs-headscale-comparison-guide.webp"
coverAlt: "Ilustração de uma rede em malha com dispositivos ligados por linhas luminosas sobre um fundo escuro. Os dispositivos aparecem como ícones estilizados em cores vivas, que representam ligações seguras."
coverCaption: ""
---

## Introdução

O **Tailscale** gere o serviço de coordenação da sua VPN em malha [WireGuard](https://www.wireguard.com/). O **Headscale** permite-lhe alojar um servidor de coordenação compatível e usar os clientes Tailscale nos seus dispositivos. Escolha entre um serviço gerido e a responsabilidade direta pelo servidor, pelos dados e pela recuperação.

Ambas as opções suportam ligações diretas entre pares. Se os pares precisarem de um retransmissor, o percurso do tráfego depende da configuração e dos servidores acessíveis a ambos os dispositivos.

______

## Como funcionam as VPNs em malha e o WireGuard

Antes da comparação, importa conhecer a tecnologia em que estas soluções assentam:

### O que é o WireGuard?

O **WireGuard** é um protocolo de VPN moderno e de alto desempenho que oferece:
- **Desempenho excecional:** Até 10 vezes mais rápido do que o OpenVPN
- **Superfície de ataque reduzida:** Cerca de 4 000 linhas de código, face a mais de 100 000 no OpenVPN
- **Criptografia moderna:** Curve25519, ChaCha20, Poly1305
- **Integração no kernel do Linux:** Desde o Linux 5.6 (2020)

### O que é uma VPN em malha?

Uma **VPN em malha** estabelece ligações diretas entre dispositivos, evitando encaminhar todo o tráfego por um servidor central:
- **Ligações diretas:** Os dispositivos ligam-se diretamente entre si sempre que possível
- **Travessia de NAT:** Atravessa automaticamente firewalls e dispositivos NAT
- **Menor latência:** Evita saltos desnecessários por servidores centrais
- **Melhor desempenho:** Aproveita toda a largura de banda disponível entre pares

### O papel dos servidores de coordenação

O WireGuard é um protocolo. Para criar uma VPN em malha, precisa de um **servidor de coordenação** (ou plano de controlo) que:
- Gira a autenticação e a autorização dos dispositivos
- Distribui as chaves públicas dos pares
- Facilite a travessia de NAT e a descoberta de pares
- Gira as políticas de controlo de acesso
- Forneça resolução de nomes por DNS na rede

O **Tailscale** e o **Headscale** são servidores de coordenação que realizam estas tarefas.

______

## Tailscale vs. Headscale: visão geral

| Aspeto | Tailscale | Headscale |
| --- | --- | --- |
| **Plano de controlo** | O Tailscale aloja e mantém o serviço | Aloje e mantenha o servidor |
| **Licença** | Serviço alojado com componentes de cliente de código aberto | Servidor com licença BSD de três cláusulas |
| **Software cliente** | Clientes Tailscale | Clientes Tailscale compatíveis |
| **Âmbito da rede** | Tailnet gerida na consola de administração | Uma tailnet por servidor Headscale |
| **Custos** | Preço do plano e encargos de utilização, quando aplicáveis | Alojamento, largura de banda e tempo da equipa |

______

{{< section-alias "roteiro-e-desenvolvimento-futuro" "roteiro-do-tailscale-2026" "estado-do-headscale-2026" >}}

## Comparação detalhada de funcionalidades

Esta tabela compara o serviço alojado do Tailscale com o **Headscale v0.29.9**. Verifique os limites do seu plano Tailscale e da plataforma cliente. Ao instalar o Headscale, consulte a documentação da versão do servidor e teste os clientes e as políticas que pretende usar. [Funcionalidades do Tailscale](https://tailscale.com/docs/features) · [Funcionalidades do Headscale v0.29.9](https://github.com/juanfont/headscale/blob/v0.29.9/docs/about/features.md)

### Funcionalidades de rede essenciais

| Funcionalidade | Tailscale | Headscale v0.29.9 |
| --- | --- | --- |
| **Malha WireGuard e travessia de NAT** | Suportadas | Suportadas através dos clientes Tailscale |
| **Encaminhadores de sub-rede e nós de saída** | Suportados | Suportados |
| **Comutação em caso de falha de rota** | Encaminhadores redundantes que anunciam o mesmo prefixo | Comutação entre rotas com o mesmo prefixo. Planeie separadamente a recuperação do servidor de coordenação |
| **MagicDNS e DNS dividido** | Suportados | Suportados, com registos DNS adicionais opcionais |
| **IPv4 e IPv6** | Suportados | Suportados |

Consulte a [comutação em caso de falha de rota no Headscale](https://headscale.net/stable/ref/routes/#high-availability).

### Controlo de acesso e segurança

| Funcionalidade | Tailscale | Headscale v0.29.9 |
| --- | --- | --- |
| **ACL, Grants e etiquetas** | Suportados | Suportados com limites na sintaxe das políticas |
| **Fornecedor de identidade** | Autenticação gerida com fornecedores compatíveis | Registo por OIDC. Os atributos de grupo do OIDC não preenchem grupos de ACL |
| **Regras de conformidade dos dispositivos** | Os atributos variam conforme o plano | Sem suporte |
| **Tailnet Lock** | Suportado | Sem suporte |

Consulte os [limites das políticas do Headscale](https://headscale.net/stable/ref/policy/), a [configuração OIDC do Headscale](https://headscale.net/stable/ref/oidc/) e a [documentação do Tailnet Lock no Tailscale](https://tailscale.com/docs/features/tailnet-lock).

### Gestão e administração

| Funcionalidade | Tailscale | Headscale v0.29.9 |
| --- | --- | --- |
| **Administração** | Consola de administração alojada e API REST | Linha de comandos do servidor e API REST e gRPC. As interfaces web da comunidade são projetos separados |
| **Clientes móveis** | Tailscale para Android e iOS | As mesmas aplicações configuradas para um servidor de coordenação personalizado |
| **Registos de fluxos de rede** | Disponíveis nos planos elegíveis | Sem suporte. Use os registos do servidor e dos clientes para diagnóstico |

Consulte a [documentação da API do Headscale](https://headscale.net/stable/ref/api/) e os [registos de fluxos de rede do Tailscale](https://tailscale.com/docs/features/logging/network-flow-logs).

### Funcionalidades avançadas

| Funcionalidade | Tailscale | Headscale v0.29.9 |
| --- | --- | --- |
| **Tailscale SSH** | Suportado em clientes compatíveis | Suportado. Verifique a plataforma cliente e a política SSH |
| **Taildrop e Taildrive** | Suportados | Suportados |
| **Serve e Funnel** | Partilha privada com Serve e pública com Funnel | Nenhuma das duas funcionalidades está disponível nesta versão |
| **DERP** | Mapa de retransmissores do Tailscale com opções para retransmissores personalizados | Mapa de retransmissores do Tailscale por predefinição, com opção de DERP integrado ou personalizado |
| **Peer Relay** | Requer um dispositivo retransmissor configurado e acessível | Suportado com clientes compatíveis e uma política de retransmissão |

______

## Comparação de preços (2026)

### Preços do Tailscale

Consulte o plano atual para verificar os limites de utilizadores e recursos, as funcionalidades disponíveis e a faturação. O plano **Personal** é gratuito para uso pessoal. Inclui até seis utilizadores, um número ilimitado de dispositivos de utilizador e uma quota própria para recursos com etiquetas. Dimensione as instalações pagas de acordo com o plano aplicável. [Preços do Tailscale](https://tailscale.com/pricing)

### Custos do Headscale

O Headscale não cobra pela licença de software. Reserve orçamento para **alojamento, largura de banda dos retransmissores, monitorização, cópias de segurança e tempo da equipa**. Inclua a recuperação e qualquer infraestrutura de identidade ou retransmissão independente na comparação do custo total.

______

## Comparação de desempenho

{{< section-alias "testes-de-desempenho-em-condições-reais-2026" "testes-de-débito-entre-pares" "testes-de-latência" >}}

### Latência e débito

As **ligações diretas** transportam o tráfego WireGuard entre pares por UDP. Com os mesmos dispositivos, versões do cliente e condições de rede, a troca do servidor de coordenação por si só não permite prever uma diferença de velocidade. O processador dos dispositivos, a capacidade do percurso e as condições da rede influenciam o resultado. Os percursos diretos costumam ter menor latência e maior débito, pois evitam a passagem pelo retransmissor. [Tipos de ligação no Tailscale](https://tailscale.com/docs/reference/connection-types)

As **ligações por retransmissão** transportam o mesmo tráfego cifrado de ponta a ponta através de outro dispositivo. Os clientes Tailscale começam normalmente por **DERP** e depois tentam uma ligação direta por UDP. Se falhar, usam um **Peer Relay** configurado e acessível, quando disponível. Caso contrário, continuam a usar DERP. A distância, a largura de banda disponível e a carga do retransmissor afetam a latência e o débito. O Headscale usa o mapa DERP do Tailscale por predefinição. Também pode adicionar retransmissores integrados ou personalizados. Se remover todos os outros retransmissores, um único servidor DERP integrado torna-se um ponto único de falha. [Configuração DERP no Headscale](https://headscale.net/stable/ref/derp/)

Para comparar os percursos, execute `tailscale ping <peer>` e consulte `tailscale status` durante a transferência. Uma resposta inicial por DERP seguida de uma resposta direta indica uma mudança de percurso. Repita a mesma transferência com os mesmos dispositivos, versões do cliente e sentido. Registe separadamente o tempo de ida e volta e o débito de cada percurso confirmado. Se o tráfego continuar a passar por um retransmissor, execute `tailscale netcheck` nos dois dispositivos. [Referência da linha de comandos do Tailscale](https://tailscale.com/docs/reference/tailscale-cli)

{{< section-alias "utilização-de-recursos" >}}

### Escalabilidade

O Headscale recomenda **SQLite**. O suporte para PostgreSQL está em modo de manutenção. Dimensione a instalação com um piloto que reflita o número de nós, as alterações de rota, a substituição de dispositivos e o tráfego retransmitido. [Perguntas frequentes sobre o Headscale](https://headscale.net/stable/about/faq/)

______

## Comparação de segurança

### Segurança da infraestrutura

| Aspeto | Tailscale | Headscale |
| --- | --- | --- |
| **Segurança do servidor de coordenação** | O Tailscale mantém o serviço alojado | Proteja o servidor, o TLS, a configuração e o acesso administrativo |
| **Tráfego entre pares** | O WireGuard cifra os dados de ponta a ponta | A mesma cifragem WireGuard nos clientes |
| **Autorização de nós** | O Tailnet Lock acrescenta assinaturas de nós de confiança quando ativado | O Tailnet Lock não é suportado |

### Considerações de privacidade

O Headscale permite escolher onde guarda a **base de dados de coordenação**. Considere também os metadados tratados pelo seu fornecedor de identidade, pelo fornecedor de infraestrutura e pelos retransmissores de terceiros que usar. Por exemplo, o mapa DERP predefinido ainda encaminha os clientes para os retransmissores do Tailscale quando precisam de DERP. Os pares cifram os dados de ponta a ponta nos percursos diretos e retransmitidos. [Configuração DERP no Headscale](https://headscale.net/stable/ref/derp/) · [Tipos de ligação no Tailscale](https://tailscale.com/docs/reference/connection-types)

______

## Comparação da configuração e da implementação

### Configuração do Tailscale

**Tempo necessário:** 5-10 minutos

1. **Crie uma conta** em [tailscale.com](https://tailscale.com/)
2. **Instale o cliente** em cada dispositivo (com um comando ou descarregando a aplicação)
3. **Autentique-se** com OAuth (Google, Microsoft, GitHub, etc.)
4. **Configure as ACLs** (opcional, também é possível fazê-lo mais tarde)
5. **Concluído!** A rede fica operacional de imediato

**Exemplo de instalação (Linux):**

> **Reveja o instalador antes de o executar.** Descarregue-o para um ficheiro temporário, inspecione-o e confirme a distribuição do sistema e a origem do pacote. Após a instalação, execute `tailscale version` e `tailscale status` para verificar o resultado. Se a instalação falhar, remova o pacote com o gestor de pacotes da sua distribuição e restaure o estado anterior dos pacotes a partir da cópia de segurança do sistema.

```bash
curl -fsSL https://tailscale.com/install.sh -o /tmp/tailscale-install.sh
less /tmp/tailscale-install.sh
sh /tmp/tailscale-install.sh
sudo tailscale up
```

### Configuração do Headscale

**Tempo necessário:** 30-90 minutos (na primeira vez)

1. **Provisione um servidor** (VPS com IP público e, de preferência, pelo menos 1 GB de RAM)
2. **Configure o DNS** (registo A a apontar para o servidor)
3. **Instale o Headscale** (com o gestor de pacotes ou com Docker)
4. **Configure o Headscale** (defina o URL do servidor, a base de dados, entre outros parâmetros, em config.yaml)
5. **Configure os certificados TLS** (recomenda-se o Let's Encrypt)
6. **Inicie o serviço Headscale**
7. **Crie utilizadores** pela linha de comandos com `headscale users create alice`
8. **Instale o cliente Tailscale** em cada dispositivo
9. **Configure os clientes** para usarem o servidor de coordenação personalizado
10. **Registe os nós** através de autenticação na web ou de chaves de pré-autenticação
11. **Configure as ACLs** (ficheiro policy.json)

**Exemplo de instalação do Headscale (Ubuntu):**
```bash
# Instalar o Headscale
curl -fsSL https://github.com/juanfont/headscale/releases/download/v0.29.9/headscale_0.29.9_linux_amd64.deb -o headscale.deb
sudo apt install ./headscale.deb

# Configurar o Headscale
sudo nano /etc/headscale/config.yaml
# Definir server_url como https://headscale.example.com

# Iniciar o serviço
sudo systemctl enable --now headscale

# Criar usuário
headscale users create myuser

# Na máquina cliente
sudo tailscale up --login-server=https://headscale.example.com
```

Para registar um dispositivo sem OIDC, abra o URL de registo apresentado pelo cliente e aprove o dispositivo no servidor. [Autenticação web no Headscale](https://headscale.net/stable/ref/registration/#web-authentication)

**Mais fácil de configurar:** A configuração inicial do **Tailscale** é muito mais simples.

______

## Complexidade operacional

### Gestão diária

| Tarefa | Tailscale | Headscale |
| --- | --- | --- |
| **Atualizações** | O Tailscale atualiza o plano de controlo alojado. Gira as atualizações dos clientes e dispositivos | Atualize o Headscale, o servidor e os clientes |
| **Cópias de segurança** | O Tailscale gere as cópias de segurança da plataforma. Guarde cópias da política da tailnet e das definições da instalação | Guarde cópias da base de dados, da configuração, das políticas e das chaves do servidor |
| **Recuperação** | O Tailscale recupera o serviço. Restabeleça o acesso ao fornecedor de identidade, recupere os dispositivos e verifique as rotas e as políticas | Recupere o estado da coordenação e os retransmissores que aloja, depois verifique os clientes, as rotas e as políticas |

### Trabalho de manutenção

**Tailscale.** Guarde uma cópia da política da tailnet e um plano de recuperação para o fornecedor de identidade, os dispositivos, os encaminhadores de sub-rede e os nós de saída. Durante uma falha de coordenação, os dispositivos ativos com estado em cache e chaves válidas poderão continuar a contactar pares conhecidos. Os novos registos e as alterações às políticas dependem do serviço de coordenação. [Documentação sobre a política da tailnet](https://tailscale.com/docs/features/tailnet-policy-file) · [Comportamento durante uma falha de coordenação do Tailscale](https://tailscale.com/docs/reference/coordination-server-down) · [Segurança da plataforma Tailscale](https://tailscale.com/security)

**Headscale.** Antes de atualizar, pare o serviço e guarde uma cópia da base de dados e da configuração fora do servidor. Inclua os ficheiros de políticas e as chaves do servidor guardados separadamente, bem como os segredos TLS ou OIDC fora dos diretórios habituais. Siga a ordem documentada das versões menores estáveis, use a correção mais recente de cada uma e consulte as notas de versão para identificar alterações na configuração. Teste o restauro de um estado coerente da base de dados e da configuração antes de depender da cópia. Após a recuperação, verifique o registo, as regras de acesso, as rotas, o DNS e uma ligação por retransmissão. [Guia de atualização e cópias de segurança do Headscale](https://headscale.net/stable/setup/upgrade/)

Se gerir o plano de controlo, faça o [exercício de cópia de segurança e restauro do Headscale num servidor de substituição](/articles/headscale-backup-restore-drill/).

**Monitoramento.** Designe uma pessoa para verificar a disponibilidade do plano de controle, a validade dos certificados TLS e falhas nos backups. Envie alertas por um canal independente do servidor Headscale. Mantenha privado o [endpoint de métricas do Headscale](https://headscale.net/stable/ref/debug/).

______

## Recomendações por caso de uso

### Escolha o Tailscale se:

Escolha o **Tailscale** se pretende que o fornecedor opere o plano de controlo, se precisa de funcionalidades como Tailnet Lock ou Funnel ou se necessita de um contrato de suporte comercial. Confirme as condições do plano e atribua a alguém a responsabilidade pelas atualizações dos clientes e pela recuperação dos dispositivos.

### Escolha o Headscale se:

Escolha o **Headscale** se pretende alojar a base de dados de coordenação e tem um operador responsável por aplicar correções ao servidor, manter o acesso aos retransmissores e testar a recuperação. Antes de migrar, teste cada funcionalidade e plataforma cliente de que precisa.

### Abordagem híbrida: use ambas as soluções

Algumas organizações usam **ambas as soluções**:

1. **Tailscale em produção** - Infraestrutura crítica com SLA e suporte
2. **Headscale para desenvolvimento e testes** - Ambientes de desenvolvimento com custos reduzidos
3. **Tailscale para utilizadores sem experiência técnica** - Integração simples dos colaboradores
4. **Headscale para equipas técnicas** - Engenheiros com experiência em alojamento próprio

______

## Cenários de migração

### Migração do Tailscale para o Headscale

**Motivação:** Reduzir custos, garantir soberania sobre os dados e aumentar o controlo

**Processo:**
1. Implemente um servidor Headscale e valide o seu funcionamento
2. Teste o Headscale com um subconjunto de dispositivos não críticos
3. Exporte as ACLs do Tailscale e adapte-as ao Headscale
4. Migre gradualmente os dispositivos para o servidor de coordenação do Headscale
5. Atualize as configurações de DNS e as rotas de sub-rede
6. Cancele a subscrição do Tailscale

**Desafios:**
- Não existe uma ferramenta de migração automática
- Tem de voltar a autenticar todos os dispositivos
- A sintaxe das ACLs é compatível, mas exige testes

**Tempo necessário:** 5-20 horas, consoante a complexidade

### Migração do Headscale para o Tailscale

**Motivação:** Reduzir o trabalho operacional e obter funcionalidades empresariais e melhor suporte

**Processo:**
1. Crie uma conta no Tailscale e configure as ACLs
2. Instale os clientes Tailscale (é possível substituir os clientes existentes no mesmo dispositivo)
3. Inicie sessão em cada dispositivo na tailnet alojada de destino. Nas plataformas com uma linha de comandos compatível, use `tailscale login --login-server=https://controlplane.tailscale.com`
4. Verifique as ligações e os controlos de acesso
5. Desative o servidor Headscale

**Desafios:**
- Tem de voltar a autenticar todos os dispositivos
- Alguns utilizadores poderão precisar de contas Tailscale (e-mail ou SSO)
- É preciso gerir a mudança e comunicá-la aos utilizadores

**Tempo necessário:** 2-8 horas, consoante a dimensão da rede

______

## Comunidade e ecossistema

### Ecossistema do Tailscale

| Recurso | Disponibilidade |
|----------|--------------|
| **Documentação oficial** | ✅ Abrangente e atualizada |
| **Fórum da comunidade** | ✅ Fórum ativo com participação da equipa do Tailscale |
| **Servidor Discord** | ✅ Muito ativo, com uma equipa que responde prontamente |
| **GitHub Issues** | ❌ Código fechado (comentários e sugestões no fórum) |
| **Stack Overflow** | ✅ Etiqueta ativa com mais de 2 000 perguntas |
| **Tutoriais no YouTube** | ✅ Conteúdo oficial e da comunidade |
| **Integrações** | ✅ Docker, Kubernetes, Terraform, Synology, QNAP, etc. |

### Ecossistema do Headscale

| Recurso | Disponibilidade |
|----------|--------------|
| **Documentação oficial** | ✅ Boa, mantida pela comunidade |
| **Fórum da comunidade** | ⚠️ A comunidade usa o GitHub Discussions como fórum |
| **Servidor Discord** | ✅ Servidor comunitário ativo |
| **GitHub Issues** | ✅ Código aberto, rastreador de problemas ativo (mais de 38,9 mil estrelas) |
| **Stack Overflow** | ⚠️ Comunidade menor (~100 perguntas) |
| **Tutoriais no YouTube** | ⚠️ Conteúdo criado pela comunidade |
| **Interfaces web** | ⚠️ Várias opções da comunidade (Headscale-UI, Headplane, ouroboros) |
| **Operador Kubernetes** | ⚠️ Operador mantido pela comunidade |

**Dimensão da comunidade (2026):**
- **Tailscale:** Mais de 100 000 membros ativos na comunidade, com o apoio de uma empresa bem financiada
- **Headscale:** Mais de 10 000 membros ativos na comunidade, projeto de código aberto

______

## Exemplos de configuração avançada

### Headscale com Docker Compose

```yaml
version: '3'
services:
  headscale:
    image: headscale/headscale:0.29.9
    container_name: headscale
    restart: unless-stopped
    ports:
      - "127.0.0.1:8080:8080"  # API/web
      - "443:443"              # HTTPS
      - "3478:3478/udp"        # STUN
    volumes:
      - ./config:/etc/headscale
      - ./data:/var/lib/headscale
    command: serve
    environment:
      - TZ=UTC
```

### Exemplo de ACL para o Headscale

```json
{
  "groups": {
    "group:admin": ["alice@", "bob@"],
    "group:developers": ["charlie@", "diana@"]
  },
  "hosts": {
    "production-db": "100.64.0.10/32",
    "staging-db": "100.64.0.20/32"
  },
  "acls": [
    {
      "action": "accept",
      "src": ["group:admin"],
      "dst": ["*:*"]
    },
    {
      "action": "accept",
      "src": ["group:developers"],
      "dst": ["staging-db:5432", "autogroup:self:*"]
    }
  ]
}
```

### Configuração do cliente Tailscale (com Headscale)

```bash
# Linux
sudo tailscale up \
  --login-server=https://headscale.example.com \
  --accept-routes \
  --advertise-tags=tag:server

# Com uma chave de pré-autenticação
headscale preauthkeys create --user engineering --expiration 1h

sudo tailscale up \
  --login-server=https://headscale.example.com \
  --authkey=<YOUR_AUTH_KEY>
```

______

## Resolução de problemas comuns

### Problemas no Tailscale

| Problema | Solução |
|---------|----------|
| **Não é possível estabelecer ligação com o servidor de coordenação** | Verifique a firewall e a ligação à Internet |
| **A ligação direta falha** | Verifique ambos os dispositivos com `tailscale netcheck`. Use `tailscale status` para identificar o percurso retransmitido em uso |
| **Latência elevada** | Confirme que a ligação foi estabelecida diretamente, sem retransmissão |
| **Chave expirada** | Volte a autenticar-se ou desative a expiração da chave na consola de administração |
| **A ACL bloqueia o tráfego** | Reveja as regras de ACL e teste a configuração |

### Problemas no Headscale

| Problema | Solução |
|---------|----------|
| **Os nós não se registam** | Confirme que o URL do Headscale está acessível e verifique o certificado TLS |
| **A resolução de nomes por DNS falha** | Confirme que o MagicDNS está configurado corretamente em config.yaml |
| **A retransmissão DERP não funciona** | Confirme que a porta STUN (3478/udp) está aberta e verifique a configuração do DERP |
| **Os nós ficam offline após o reinício** | Confirme que os clientes estão configurados para arrancar com o sistema |
| **As alterações às ACLs não têm efeito** | Recarregue o Headscale com `systemctl reload headscale` |
| **Base de dados corrompida** | Restaure a base de dados e a configuração correspondente a partir de uma cópia de segurança verificada |

### Comandos de diagnóstico

```bash
# Diagnóstico do Tailscale
tailscale status
tailscale netcheck
tailscale ping <hostname>
tailscale debug derp

# Diagnóstico do Headscale
headscale nodes list
headscale nodes list-routes
journalctl -u headscale -f  # Ver registros
```

______

## Boas práticas de segurança

### Para ambas as soluções

1. **Ative a expiração das chaves** - Exija nova autenticação regularmente
2. **Aplique o princípio do menor privilégio** - Conceda apenas o acesso necessário nas ACLs
3. **Etiquete os nós de infraestrutura** - Separe os dispositivos dos utilizadores dos servidores
4. **Ative a MFA** - Exija autenticação multifator no início de sessão
5. **Consulte os registos** - Consulte os registos de auditoria e diagnóstico disponíveis na sua instalação
6. **Mantenha os clientes atualizados** - Aplique prontamente as correções de segurança

### Segurança específica do Headscale

1. **Reforce a segurança do sistema operativo do servidor** - Siga os referenciais CIS e desative serviços desnecessários
2. **Use o Let's Encrypt** - Automatize a gestão dos certificados TLS
3. **Configure o fail2ban** - Previna tentativas de força bruta
4. **Faça cópias de segurança regulares** - Automatize as cópias de segurança da base de dados para um local separado
5. **Atualize prontamente** - Acompanhe os lançamentos do Headscale para identificar correções de segurança
6. **Segmente a rede** - Isole o servidor Headscale numa VLAN de gestão
7. **Ative a firewall** - Exponha apenas as portas necessárias (443, 3478/udp)

______

## Conclusão

Escolha o **Tailscale** para ter a coordenação gerida ou o **Headscale** para assumir a coordenação e a recuperação. Decida com base nas funcionalidades de que precisa e nos percursos usados pelos seus dispositivos. Antes da mudança, teste uma ligação representativa a partir de cada rede.

______

## Referências e recursos

1. [Site oficial do Tailscale](https://tailscale.com/)
2. [Documentação do Tailscale](https://tailscale.com/kb/)
3. [Documentação oficial do Headscale](https://headscale.net/)
4. [Repositório do Headscale no GitHub](https://github.com/juanfont/headscale)
5. [Site oficial do WireGuard](https://www.wireguard.com/)
6. [Blog do Tailscale - Como funciona o Tailscale](https://tailscale.com/blog/how-tailscale-works/)
7. [Arquitetura de confiança zero do NIST](https://csrc.nist.gov/publications/detail/sp/800-207/final)
8. [Documento técnico do WireGuard](https://www.wireguard.com/papers/wireguard.pdf)
