---
title: "E se o RSA fosse quebrado hoje?"
date: 2026-12-03
lastmod: 2026-12-03
draft: false
toc: true
description: "Veja o que uma quebra prática do RSA poderia expor, quais sessões TLS manteriam a confidencialidade e como recuperar certificados, tokens e sistemas de assinatura."
genre: ["Criptografia", "Resposta a incidentes"]
tags: ["RSA", "comprometimento de chaves criptográficas", "TLS", "sigilo futuro", "PKI", "assinatura de código", "agilidade criptográfica"]
cover: "/img/cover/what-if-rsa-were-broken-today.webp"
coverAlt: "Um componente cerâmico rachado numa placa de circuito escura com trilhas azuis e âmbar."
coverCaption: ""
---

Se alguém demonstrasse um método confiável e acessível para recuperar chaves privadas RSA a partir de chaves públicas comuns, dois pontos exigiriam atenção imediata. **Dados gravados e protegidos por transporte de chaves RSA poderiam se tornar legíveis. Sistemas que confiam em assinaturas RSA poderiam aceitar identidades, tokens ou atualizações falsificados.** Sessões TLS anteriores que usaram Diffie-Hellman efêmero manteriam a confidencialidade contra a recuperação isolada de chaves RSA, desde que a troca permanecesse segura e os segredos da sessão continuassem privados. [RFC 10015, transporte de chaves em TLS legado](https://www.rfc-editor.org/rfc/rfc10015.html) · [RFC 9846, TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)

Este é um incidente hipotético. Na avaliação de 3 de dezembro de 2026, a BSI da Alemanha não encontrou, com base nas informações disponíveis, uma ameaça imediata e generalizada à criptografia implantada normalmente. A resposta abaixo pressupõe um método verificado de forma independente para recuperar chaves privadas RSA a um custo relevante para os sistemas afetados. Para entender como um computador quântico poderia chegar a esse ponto, leia o [guia de migração pós-quântica](/articles/post-quantum-cryptography-rsa-migration/). [Avaliação da BSI de dezembro de 2026](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261203_Umstieg_quantensichere_Kryptografie.html)

## O que caracterizaria uma quebra do RSA?

A primeira decisão é **quais chaves e operações o resultado compromete**. Uma chave pública RSA contém o módulo. Fatorar um módulo gerado corretamente a um custo prático permitiria reconstruir a capacidade da chave privada, afetando tanto a criptografia RSA quanto as assinaturas RSA para os tamanhos de chave abrangidos. Uma falha numa biblioteca ao tratar um modo de criptografia teria um alcance mais limitado. O vazamento de uma chave privada aponta para os sistemas que compartilham essa chave e para a confiança que ela delega. [RFC 8017, criptografia e assinaturas RSA](https://www.rfc-editor.org/rfc/rfc8017.html) · [NIST SP 800-57 Parte 1, comprometimento de chaves](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

| Resultado relatado | O que confirmar antes de agir | Primeira resposta |
|---|---|---|
| Uma chave privada exposta | Onde a mesma chave e a confiança associada são reutilizadas | Substituir a chave e remover a confiança afetada |
| Falha numa biblioteca ou no preenchimento | Quais versões, operações e configurações estão expostas | Aplicar a correção, desativar o modo afetado e avaliar a exposição da chave |
| Recuperação prática de chaves privadas RSA | Quais tamanhos de chave e distribuições comuns são afetados e qual o custo por chave | Planejar a remoção das dependências RSA afetadas nos produtos |

Mesmo uma hora por chave seria relevante para uma autoridade certificadora, um emissor de tokens ou um assinador de atualizações. Uma única chave confiável poderia abranger milhares de sistemas. O mesmo custo tem outro efeito em chaves geradas independentemente e distribuídas por serviços sem relação entre si. Peça **os recursos por chave, a taxa de falha e provas de reprodução independente** antes de usar uma demonstração como medida de exposição em larga escala. Alterar o preenchimento ou o hash não corrige o comprometimento de uma chave privada RSA recuperada. [RFC 8017](https://www.rfc-editor.org/rfc/rfc8017.html) · [Orientações do NIST sobre gestão de chaves](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

## Que tráfego passado poderia se tornar legível?

### Transporte de chaves RSA em TLS antigo

No TLS legado com troca de chaves `TLS_RSA_*`, o cliente criptografa o segredo pré-mestre com a chave pública RSA do servidor. Se alguém tiver gravado o handshake completo e o tráfego criptografado, a recuperação posterior da chave privada RSA exporá o material usado para derivar as chaves de tráfego. A cifra de dados poderia ser AES-256. A fragilidade está em como a sessão obteve a chave AES. **Renovar hoje o certificado do servidor não protegeria as gravações anteriores.** A RFC 10015 deprecia o transporte de chaves RSA no TLS 1.2 e no DTLS 1.2. [RFC 10015, transporte de chaves RSA](https://www.rfc-editor.org/rfc/rfc10015.html)

### Diffie-Hellman efêmero com autenticação RSA

Numa conexão TLS 1.2 `ECDHE_RSA`, o Diffie-Hellman efêmero de curva elíptica estabelece o segredo compartilhado e o RSA autentica a troca. O TLS 1.3 também aceita assinaturas RSA para autenticação, enquanto seus handshakes completos de chave pública usam um estabelecimento de chaves separado. Recuperar apenas a chave de assinatura RSA não revelaria o segredo efêmero a partir da gravação. **Conexões futuras ficam expostas à falsificação de identidade se os clientes continuarem confiando na autenticação comprometida.** O atacante também precisaria de uma forma de apresentar um endpoint falsificado a esses clientes. [RFC 10015](https://www.rfc-editor.org/rfc/rfc10015.html) · [RFC 9846, autenticação e sigilo futuro](https://www.rfc-editor.org/rfc/rfc9846.html)

{{< figure src="rsa-tls-retrospective-exposure.webp" alt="Dois caminhos TLS. O transporte de chaves RSA expõe o tráfego gravado após a recuperação da chave do servidor. Diffie-Hellman efêmero mantém o tráfego passado protegido contra a recuperação isolada do RSA, enquanto sessões futuras autenticadas por RSA ficam expostas à falsificação de identidade." caption="Compare o estabelecimento de chaves e a autenticação em cada conexão gravada." >}}

Essa distinção vale para uma **quebra apenas do RSA**. Um sistema quântico capaz de executar o algoritmo de Shor em escala suficiente também ameaçaria os logaritmos discretos usados pelo Diffie-Hellman tradicional e pelas curvas elípticas. Avalie separadamente sessões retomadas e dados antecipados, pois as propriedades de estabelecimento de chaves são diferentes das de handshakes completos. Uma sessão com estabelecimento híbrido de chaves ML-KEM tem outra dependência de confidencialidade, mas a cadeia de certificados e as assinaturas do handshake precisam de avaliação própria. [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) · [RFC 9846, retomada e dados antecipados](https://www.rfc-editor.org/rfc/rfc9846.html) · [RFC 10024, grupos TLS híbridos](https://www.rfc-editor.org/rfc/rfc10024.html)

### E-mails criptografados, backups e exportações

Os dados armazenados apresentam uma divisão semelhante. Um arquivo criptografado costuma guardar o texto cifrado AES junto com uma cópia da chave de dados encapsulada para cada destinatário. **A recuperação de uma chave RSA de destinatário colocaria em risco todas as cópias antigas acessíveis encapsuladas com essa chave.** Consulte o envelope ou os registros de gestão de chaves para identificar o algoritmo de encapsulamento usado. S/MIME e CMS aceitam vários mecanismos, portanto o formato do arquivo, por si só, não comprova exposição. [RFC 8551, S/MIME](https://www.rfc-editor.org/rfc/rfc8551.html) · [RFC 9690, RSA-KEM em CMS](https://www.rfc-editor.org/rfc/rfc9690.html)

Se terceiros já tiverem a chave encapsulada antiga e o texto cifrado, reencapsular a sua cópia deixa a deles disponível para descriptografia. Para dados sob seu controle, use novas chaves de dados com um mecanismo de encapsulamento compatível e criptografe novamente quando as chaves existentes possam ter sido expostas. Aplique seus requisitos de retenção a arquivos, backups imutáveis e evidências de incidentes preservadas. [NIST SP 800-57 Parte 1, recuperação e comprometimento de chaves](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

## Quais identidades deixariam de ser confiáveis?

### Sites e autoridades certificadoras

Comece pela **cadeia completa de certificados**. Uma chave RSA final autentica um site ou conjunto de nomes específico. Uma chave de CA comprometida tem efeito mais amplo porque os clientes confiam em certificados emitidos sob a autoridade da CA, dentro das restrições de nome e política aplicáveis. Um certificado final com chave pública de curva elíptica ainda poderia depender de uma CA intermediária RSA ou de uma âncora de confiança RSA. Verifique cada chave emissora e a assinatura de handshake que o cliente aceita. [RFC 5280, validação do caminho de certificação](https://www.rfc-editor.org/rfc/rfc5280.html) · [RFC 9846, autenticação de certificados](https://www.rfc-editor.org/rfc/rfc9846.html)

Uma chave final comprometida costuma exigir nova chave, revogação e reemissão. **Uma quebra ampla do algoritmo também exigiria mudanças coordenadas no que os clientes e repositórios de confiança aceitam.** Um certificado novo que use o RSA afetado recriaria a dependência. Se a CA comprometida continuar confiável, substituir apenas o certificado de um site legítimo ainda deixará os clientes aceitarem outro certificado válido emitido por essa CA. Coordene as medidas da CA e dos repositórios de confiança, teste a cadeia substituta com a frota real de clientes e considere os sistemas com chaves fixadas. [Requisitos básicos de TLS do CA/Browser Forum](https://cabforum.org/working-groups/server/baseline-requirements/requirements/) · [RFC 5280](https://www.rfc-editor.org/rfc/rfc5280.html)

{{< figure src="rsa-certificate-trust-path.webp" alt="Um cliente confia numa raiz RSA e numa intermediária RSA. A intermediária assina um certificado final ECDSA, mantendo a conexão dependente do RSA no nível do emissor." caption="O algoritmo da chave pública no certificado final é uma dependência. Verifique também as chaves emissoras e a âncora de confiança." >}}

### Tokens de API e acesso administrativo

Uma API que aceita `RS256` confia em assinaturas RSA sobre declarações de tokens. Se a chave privada do emissor puder ser recuperada, um token falsificado poderá passar pela verificação de assinatura em serviços que ainda confiam na chave pública correspondente. **Uma validade curta limita o tempo de uso de um token roubado.** A chave recuperada ainda poderá assinar tokens novos enquanto os serviços a aceitarem. Identifique todos os serviços que aceitam o emissor, deixe de aceitar a chave e o algoritmo de assinatura afetados conforme necessário e verifique as chaves de assinatura armazenadas em cache nos gateways de API e aplicativos. [RFC 7518, algoritmos JOSE](https://www.rfc-editor.org/rfc/rfc7518.html) · [RFC 8725, práticas recomendadas para JWT](https://www.rfc-editor.org/rfc/rfc8725.html)

O SSH também separa a autenticação do host e do usuário da troca de chaves de transporte. `rsa-sha2-256` e `rsa-sha2-512` usam chaves RSA com funções hash mais fortes que o antigo esquema de assinatura `ssh-rsa`. A recuperação de uma chave RSA também afetaria essas assinaturas. Verifique as chaves de host dos servidores confiáveis, as chaves de usuário e as autoridades certificadoras SSH antes de declarar um ambiente seguro. Garanta um meio verificado para os clientes receberem novas chaves de host. [RFC 8332, assinaturas RSA em SSH](https://www.rfc-editor.org/rfc/rfc8332.html) · [RFC 9142, troca de chaves SSH](https://www.rfc-editor.org/rfc/rfc9142.html)

### Software, firmware e assinaturas de longa duração

As atualizações de software dependem das chaves que os clientes reconhecem. Se um dispositivo confiar numa raiz de assinatura RSA afetada, instalar um novo assinador no servidor de compilação muda a próxima versão, mas não altera a política de verificação do dispositivo. Planeje **como os verificadores instalados receberão uma nova âncora de confiança e rejeitarão assinaturas antigas** antes de depender da substituição. Se todas as chaves autorizadas para a transição de confiança estiverem comprometidas, a recuperação poderá exigir um canal independente de distribuição ou provisionamento. [Especificação do The Update Framework, chaves raiz e recuperação](https://theupdateframework.github.io/specification/latest/)

Para uma versão antiga, preserve artefatos comprovadamente íntegros, hashes, metadados assinados e registros independentes. Um carimbo de data e hora só ajuda se a própria cadeia de confiança e as evidências do horário continuarem confiáveis. Verifique a origem do carimbo e qual política de validação rege assinaturas históricas. [RFC 3161, protocolo de carimbo de data e hora](https://www.rfc-editor.org/rfc/rfc3161.html) · [Orientações do NIST sobre gestão de chaves](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)

{{< youtube id="TRp1TyHHvoI" title="Did AI Just Crack Encryption?" enable="true" >}}

## O que os responsáveis pela resposta devem fazer primeiro?

### 1. Confirme o escopo e preserve as evidências

Trate o primeiro relato como uma pista de incidente. Identifique a operação afetada, a faixa de tamanhos de chave, os recursos necessários, a demonstração e a avaliação independente. Registre separadamente o que a organização confirmou e as perguntas ainda abertas. Preserve **metadados do handshake, cadeias de certificados, identificadores de chaves de assinatura, versões de repositórios de confiança, artefatos comprovadamente íntegros e registros relevantes**. Proteja evidências restritas de acordo com sua política de resposta a incidentes. Você precisa de evidências históricas para avaliar a exposição da confidencialidade e das configurações atuais para avaliar o risco de falsificação de identidade. [NIST SP 800-61 Rev. 3, resposta a incidentes](https://csrc.nist.gov/pubs/sp/800/61/r3/final)

### 2. Ordene o trabalho pelo risco à confiança e à confidencialidade

| Dependência | Evidências a recolher | Primeira medida de contenção |
|---|---|---|
| CA RSA ou autoridade de assinatura | Caminho de confiança, verificadores e chaves delegadas | Coordenar revogação ou desconfiança e estabelecer uma substituição verificada |
| Assinador de tokens RSA | IDs de chaves do emissor e dos verificadores, algoritmos aceitos, distribuição de chaves | Deixar de aceitar o assinador afetado e restaurar um caminho de assinatura verificado |
| Transporte antigo de chaves TLS RSA | Sessões negociadas em cada trecho da rede e IDs históricos de chaves afetadas | Remover o transporte de chaves RSA e avaliar a exposição do tráfego retido |
| Chave de dados encapsulada em RSA | Cópias de texto cifrado, chaves dos destinatários e retenção | Proteger as cópias acessíveis e renovar o material de criptografia exposto |
| Assinatura de firmware ou pacote | Âncoras de confiança dos dispositivos, política de atualização e mecanismo de recuperação | Verificar uma transição segura de confiança antes de retomar o caminho de atualização afetado |

As prioridades dependem de **qual confiança alcança mais sistemas e qual perda de confidencialidade é mais difícil de reverter**. Um provedor de identidade com troca TLS híbrida também precisa avaliar as chaves de assinatura de tokens. Dê atenção antecipada a um gateway antigo se os dados que ele transportava continuarem sensíveis por anos. Registre o responsável e as evidências necessárias para encerrar cada ação. [NIST SP 800-57 Parte 1](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final) · [Orientações do NIST sobre agilidade criptográfica](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)

### 3. Substitua a confiança e teste o resultado em caminhos reais

Escolha substituições de acordo com a falha confirmada. Se um resultado clássico afetar o RSA e uma análise independente apoiar algoritmos de curva elíptica, uma opção existente de curva elíptica poderá oferecer contenção de curto prazo para um aplicativo com pares compatíveis. Se a ameaça também alcançar logaritmos discretos, planeje o estabelecimento de chaves e a autenticação pós-quânticos para cada protocolo. **ML-KEM e ML-DSA têm funções diferentes.** Antes de aplicar a substituição, confirme os grupos compatíveis, a cadeia de certificados, o módulo criptográfico aprovado e o serviço quando necessário, além do caminho de recuperação. [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) · [RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html)

Teste o sucesso e a falha. Verifique se a substituição funciona nos clientes esperados, se as chaves antigas falham, se a rotação alcança verificadores em cache e se clientes sem suporte recebem uma falha controlada. Teste separadamente o trecho navegador-borda e o trecho borda-origem. Após a atualização, registre a política configurada junto com o algoritmo negociado ou aceito por cada cliente ou serviço testado. [Orientações do NIST sobre agilidade criptográfica](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)

## Um cenário prático de incidente

Uma empresa identifica três dependências RSA no serviço de benefícios. O site voltado aos clientes tem um certificado RSA para TLS 1.3 e as sessões completas analisadas usaram ECDHE efêmero. Um gateway antigo aceitava transporte RSA estático para um feed de parceiro. Os gateways de API da mesma empresa aceitam tokens de um emissor RSA. Suponha que a recuperação prática apenas de chaves RSA tenha sido confirmada e que nenhum segredo de sessão tenha vazado.

1. **A equipe de identidade** substitui o assinador de tokens e remove a chave antiga de todos os verificadores. Em ambiente controlado, testa a rejeição de um token interno de teste assinado com a chave aposentada.
2. **A equipe web** substitui a confiança do certificado afetado e verifica as novas cadeias e os algoritmos de handshake nos clientes compatíveis. As sessões ECDHE gravadas ficam fora da avaliação de descriptografia histórica por recuperação apenas de RSA.
3. **A equipe de dados** identifica os períodos e as chaves usados no feed antigo do parceiro. Desativa a troca antiga e avalia quais transferências gravadas anteriormente poderiam expor dados sensíveis.

As três dependências envolvem RSA, mas as evidências para encerrar cada uma são diferentes. Uma equipe verifica **a rejeição da chave do emissor**, outra verifica o **caminho de autenticação ativo** e a terceira registra a **exposição histórica**. Mantenha essas conclusões separadas no registro do incidente. [RFC 10015](https://www.rfc-editor.org/rfc/rfc10015.html) · [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html) · [RFC 8725](https://www.rfc-editor.org/rfc/rfc8725.html)

## O que isso significa para você?

Se usar um serviço afetado, siga o aviso verificado do serviço e aplique atualizações do navegador, do sistema operacional e dos aplicativos por canais de distribuição confiáveis. Se o serviço confirmar exposição de credenciais, altere as credenciais afetadas pelo processo de recuperação verificado. Se houver mensagens conflitantes sobre uma atualização de segurança urgente, procure o fornecedor ou serviço por um canal conhecido antes de agir.

Se operar um serviço, escolha uma transação crítica e anote **todas as chaves que estabelecem a confidencialidade, autenticam a conexão, assinam a identidade ou verificam uma atualização de software**. Registre quem controla cada verificador e como ele recebe uma substituição. Teste a mudança enquanto houver um caminho de atualização confiável. A preparação mais útil é ter evidências de que seu sistema aceitará a nova confiança e rejeitará a antiga. [NIST SP 800-61 Rev. 3](https://csrc.nist.gov/pubs/sp/800/61/r3/final) · [Orientações do NIST sobre agilidade criptográfica](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)

## Referências

- [RFC 8017, especificações de criptografia RSA](https://www.rfc-editor.org/rfc/rfc8017.html)
- [RFC 10015, descontinuação de trocas de chaves antigas de TLS 1.2 e DTLS 1.2](https://www.rfc-editor.org/rfc/rfc10015.html)
- [RFC 9846, TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)
- [RFC 5280, perfil de certificados X.509 e CRL para a Internet](https://www.rfc-editor.org/rfc/rfc5280.html)
- [NIST SP 800-57 Parte 1 Rev. 5, gestão de chaves](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final)
- [NIST SP 800-61 Rev. 3, recomendações para resposta a incidentes](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
- [NIST IR 8547, orientações para a transição pós-quântica](https://csrc.nist.gov/pubs/ir/8547/final)
- [NIST CSWP 39-upd1, considerações para alcançar agilidade criptográfica](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.39-upd1.pdf)
- [Did AI Just Crack Encryption? | Low Level](https://www.youtube.com/watch?v=TRp1TyHHvoI)
