---
title: "Criptografia pós-quântica versus RSA: o que migrar e o que ainda impede a implantação"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Compare os riscos quânticos para RSA e AES, entenda as estimativas de ataque ao RSA-2048 e planeje uma migração pós-quântica considerando TLS, suporte de fornecedores e FIPS 140-3."
genre: ["Criptografia", "Cibersegurança"]
tags: ["criptografia pós-quântica", "RSA", "ML-KEM", "ML-DSA", "TLS 1.3", "FIPS 140-3", "migração criptográfica"]
cover: "/img/cover/post-quantum-cryptography-rsa-migration.webp"
coverAlt: "Ilustração editorial de um anel e uma rede de pontos conectados ao lado de um pacote semicondutor"
coverCaption: ""
---

**A criptografia pós-quântica (PQC)** substitui algoritmos de chave pública cuja matemática seria quebrada por um computador quântico suficientemente capaz. O ganho de segurança vem da mudança do problema difícil. O RSA depende da dificuldade de fatorar um número inteiro grande. **ML-KEM**, o padrão do NIST para estabelecimento de chaves pós-quântico, depende de um problema de reticulados sem ataque prático conhecido para os parâmetros padronizados. A criptografia simétrica moderna, como AES, tem outra função e continua fazendo parte do projeto. [Visão geral do NIST sobre criptografia pós-quântica](https://www.nist.gov/cybersecurity/what-post-quantum-cryptography) · [Roteiro de transição do NIST](https://csrc.nist.gov/pubs/ir/8547/final)

**O RSA-2048 é vulnerável em teoria. Até 3 de dezembro de 2026, ninguém verificou publicamente a quebra de um módulo RSA-2048 gerado corretamente.** O algoritmo quântico existe. As demonstrações públicas de hardware ainda estão muito aquém da computação com correção de erros necessária para um ataque completo. Pesquisas assistidas por IA reduziram algumas estimativas do trabalho necessário. Essas melhorias merecem atenção mesmo antes da existência de hardware adequado. [Roteiro de transição do NIST](https://csrc.nist.gov/pubs/ir/8547/final) · [Avaliação da BSI em dezembro de 2026](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261203_Umstieg_quantensichere_Kryptografie.html) · [Pesquisa sobre circuitos RSA-2048 assistida por IA](https://arxiv.org/abs/2611.31158)

Comece pelas **conexões com informações que valem a pena roubar agora e descriptografar depois**. Atualize o estabelecimento de chaves em cada trecho de rede relevante. Em seguida, migre autenticação e assinaturas por seus próprios caminhos. Alguns ambientes já contam com padrões e suporte de software. A lacuna aparece quando um aplicativo esconde a configuração, um dos pares não consegue negociar o grupo ou o **módulo FIPS 140-3** exigido não oferece um serviço aprovado para a operação.

## Principais conclusões

- **RSA e curvas elípticas compartilham uma fraqueza quântica.** Chaves RSA maiores ampliam a margem de segurança clássica, mas mantêm o problema da fatoração. O algoritmo de Shor também se aplica aos problemas de logaritmo discreto por trás dos esquemas comuns de Diffie-Hellman e de curvas elípticas.
- **Mesmo uma futura quebra do RSA-2048 levaria tempo.** Estimativas publicadas para algumas máquinas hipotéticas variam de horas a dias, com grandes diferenças nas suposições de arquitetura e recursos. O AES enfrenta outra ameaça quântica, uma aceleração genérica na busca de chaves.
- **Uma conexão segura realiza várias tarefas criptográficas.** Uma conexão TLS pode usar estabelecimento híbrido de chaves com ML-KEM, um certificado RSA ou ECDSA e AES-GCM para os dados em trânsito. Cada escolha responde a uma pergunta de segurança diferente.
- **FIPS 203 e FIPS 140-3 respondem a perguntas distintas.** O primeiro define ML-KEM. O segundo trata dos requisitos de validação de um módulo criptográfico específico. Confirme a operação aprovada na versão, plataforma e modo exatos em avaliação.
- **Use evidências da negociação.** Uma nota de versão que diz que navegador, balanceador de carga, VPN, aplicativo ou servidor oferece PQC revela pouco sobre uma sessão. Verifique os dois pontos de extremidade e o algoritmo escolhido.
- **Proteja agora a confiança de longa duração.** Registros confidenciais são prioridade imediata porque capturas permanecem disponíveis. Planeje cedo também para firmware, raízes de certificados e assinatura de artefatos, pois a troca de chaves de verificação leva tempo.

## Por que a criptografia pós-quântica é mais forte que o RSA?

### O problema difícil muda

O RSA usa um módulo formado pela multiplicação de números primos grandes. Computadores clássicos não dispõem de um método geral prático para fatorar um módulo RSA gerado corretamente nos tamanhos recomendados. Um **computador quântico criptanaliticamente relevante**, às vezes abreviado como CRQC, teria recursos quânticos confiáveis suficientes para executar o algoritmo de Shor com parâmetros criptográficos reais. No modelo quântico pertinente, o algoritmo de Shor resolve fatoração de inteiros e logaritmos discretos em tempo polinomial. [NIST IR 8547, algoritmos vulneráveis a computadores quânticos](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

Passar de RSA-2048 para **RSA-3072** melhora a margem clássica. A orientação de gerenciamento de chaves do NIST associa esses tamanhos de módulo a cerca de 112 e 128 bits de segurança clássica, respectivamente. Nenhuma das mudanças substitui a hipótese da fatoração. **ECDH, ECDSA e EdDSA** usam curvas elípticas com chaves públicas muito menores, mas o algoritmo de Shor também se aplica ao problema de logaritmo discreto que as sustenta. [Orientação do NIST sobre gerenciamento de chaves](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final) · [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final)

**ML-KEM** muda o problema subjacente para Module Learning With Errors. Para entender o nome, imagine uma grande coleção de equações estruturadas às quais foram adicionados pequenos erros. Recuperar a informação oculta a partir dos dados públicos exige resolver um problema diferente de fatorar RSA ou calcular um logaritmo discreto em curva elíptica. **ML-DSA** também se baseia em reticulados estruturados, mas cumpre outra função criptográfica. **SLH-DSA** cria assinaturas com funções de hash e oferece uma alternativa aprovada para assinatura, de outra família matemática. [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) · [FIPS 204](https://csrc.nist.gov/pubs/fips/204/final) · [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)

### O que os processadores quânticos atuais demonstraram

Um **qubit físico** é um elemento de hardware sujeito a ruído. Um **qubit lógico** codifica informação quântica em vários qubits físicos para que a máquina detecte e corrija erros durante a execução. A medida relevante é o número de operações lógicas confiáveis que a máquina sustenta ao longo de uma computação extensa. A contagem bruta de qubits não informa as taxas de erro, as operações disponíveis nem o tempo necessário para concluir um circuito. [Pesquisa do NIST sobre computação tolerante a falhas com átomos neutros](https://www.nist.gov/publications/fault-tolerant-neutral-atom-architecture-universal-quantum-computation)

Em dezembro de 2026, pesquisadores da Quantinuum relataram **decodificação de erros em tempo real e operações lógicas universais** no Helios, usando um código que codifica oito qubits lógicos em 30 qubits físicos. O experimento demonstra um modo de corrigir erros durante operações úteis em um pequeno bloco codificado. Uma execução completa de Shor exigiria um sistema muito maior, capaz de sustentar as operações lógicas e a correção de erros necessárias durante toda a computação. Experimentos com inteiros pequenos ou circuitos de resposta conhecida não comprovam essa capacidade. [Relato de hardware da Quantinuum](https://www.quantinuum.com/blog/quantinuum-demonstrates-real-time-decoding-with-universal-logic) · [Artigo experimental](https://arxiv.org/abs/2612.02257)

### Quanto tempo levaria um ataque quântico ao RSA-2048?

**Tempo polinomial descreve como o trabalho cresce com o tamanho da entrada.** Mesmo para um tamanho específico de chave, a máquina ainda executa um circuito grande. O tempo depende da rapidez da correção de erros, da execução das operações lógicas e da resposta às medições. Hardware adicional permite paralelizar parte do trabalho. Projetos diferentes produzem estimativas distintas para o mesmo tamanho de chave. [Artigo de Shor sobre fatoração](https://arxiv.org/abs/quant-ph/9508027) · [Estimativa de recursos do Google para RSA-2048](https://research.google/pubs/how-to-factor-2048-bit-rsa-integers-with-less-than-a-million-noisy-qubits/)

| Estimativa publicada para um módulo RSA-2048 | Qubits físicos modelados | Tempo projetado de execução |
|---|---:|---:|
| Craig Gidney, Google Quantum AI, 2025 | Menos de 1 milhão de qubits ruidosos | Menos de 1 semana |
| Pappalardo e colegas, 2026, projeto compacto com cat qubits | Cerca de 23.000 cat qubits | 3,14 dias |
| Pappalardo e colegas, 2026, projeto mais rápido com cat qubits | Cerca de 611.000 cat qubits | 1,25 hora |

Essas são **estimativas de recursos para máquinas propostas**. Os dois estudos supõem um ciclo de correção de erros de 1 microssegundo e uma reação de controle de 10 microssegundos. Gidney usa um código de superfície e uma taxa de erro de porta de 0,1%. As configurações citadas com cat qubits supõem probabilidade de inversão de fase de 0,05% no nível do circuito e nenhuma inversão de bit. Contagens brutas de qubits entre projetos não representam capacidades equivalentes. As estimativas indicam quanto uma execução talvez durasse depois que existisse hardware adequado. Elas não dizem quando esse hardware ficará pronto. [Estimativa de recursos do Google](https://research.google/pubs/how-to-factor-2048-bit-rsa-integers-with-less-than-a-million-noisy-qubits/) · [Estimativas de recursos com cat qubits](https://arxiv.org/abs/2610.37839v2)

**Uma execução bem-sucedida tem como alvo um único módulo.** Recuperar a chave privada de um certificado RSA reutilizado afetaria todos os sistemas que dependem dessa mesma chave. Chaves geradas de forma independente ainda exigiriam ataques separados, e sessões TLS anteriores com sigilo futuro têm suas próprias trocas efêmeras. Essa diferença importa ao inventariar chaves de certificados compartilhadas e transporte de chaves RSA em sistemas antigos. [NIST SP 800-56B Rev. 2](https://csrc.nist.gov/pubs/sp/800/56/b/r2/final) · [TLS 1.3, RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html)

### Por que o AES continua na pilha

O **AES** protege grandes volumes de dados com uma chave secreta compartilhada pelas partes. Shor explora fatoração e logaritmos discretos, a matemática por trás dos esquemas tradicionais de chave pública. Para AES, a ameaça quântica genérica é o **algoritmo de Grover**, que reduz o número de tentativas numa busca idealizada de chaves de aproximadamente `2^k` para `2^(k/2)` para uma chave de `k` bits. Esse é um ganho quadrático. O custo de busca continua crescendo exponencialmente com o tamanho da chave. [Padrão AES do NIST](https://csrc.nist.gov/pubs/fips/197/final) · [FAQ do NIST sobre o algoritmo de Grover](https://csrc.nist.gov/projects/post-quantum-cryptography/faqs)

| Cifra simétrica | Busca exaustiva clássica, ordem de tentativas | Busca idealizada de Grover, ordem de consultas |
|---|---:|---:|
| AES-128 | `2^128` | `2^64` |
| AES-192 | `2^192` | `2^96` |
| AES-256 | `2^256` | `2^128` |

A coluna da direita conta **consultas quânticas idealizadas**, supondo uma chave escolhida aleatoriamente e texto claro e cifrado conhecidos em quantidade suficiente para identificá-la. Para estimar o tempo decorrido, considere um circuito AES reversível e muitas iterações sequenciais com correção de erros. O NIST também observa que paralelizar buscas grandes reduz a vantagem de Grover em relação a buscas clássicas paralelas. O AES-256 oferece maior margem contra a busca de chaves quando seu perfil permite ou exige esse uso. [FAQ do NIST sobre busca quântica prática](https://csrc.nist.gov/projects/post-quantum-cryptography/faqs) · [FIPS 197](https://csrc.nist.gov/pubs/fips/197/final)

**Exemplo:** Um arquivo criptografado com AES-256 ainda depende da forma como o serviço protege a chave AES. Se o arquivo contém uma chave encapsulada por RSA, uma futura quebra do RSA pode revelar essa chave e permitir a descriptografia normal do AES. Mantenha a cifra de dados e priorize a **troca ou o encapsulamento de chaves vulnerável** em cada caminho. [NIST SP 800-56B Rev. 2, transporte de chaves RSA](https://csrc.nist.gov/pubs/sp/800/56/b/r2/final)

| Tarefa criptográfica | Exemplo atual | Migração pós-quântica |
|---|---|---|
| **Estabelecer chaves de sessão** | ECDHE, DH clássico ou transporte de chaves RSA em sistemas antigos | Use um protocolo revisado que ofereça ML-KEM ou estabelecimento híbrido de chaves |
| **Comprovar identidade ou origem** | Assinaturas RSA-PSS, ECDSA ou EdDSA | Planeje assinatura e verificação compatíveis com ML-DSA ou SLH-DSA |
| **Criptografar tráfego ou arquivos** | AES em modo adequado, como AES-GCM para TLS | Mantenha criptografia simétrica adequada e proteja como suas chaves são estabelecidas e armazenadas |

*Comece pelo modelo de ameaças. Identifique a operação de chave pública que protege os dados ou a decisão de confiança antes de escolher uma substituição.*

{{< figure src="public-key-and-symmetric-roles.webp" alt="Diagrama que mostra o estabelecimento de chaves e a verificação de identidade como operações separadas antes de o AES proteger os dados do aplicativo" >}}

## Por que migrar antes de um computador quântico estar pronto?

### Colete agora, descriptografe depois

Uma terceira parte que registra trocas criptografadas hoje obtém **uma cópia do texto cifrado e dos dados públicos do handshake**. Se as partes usaram apenas estabelecimento tradicional de chaves públicas, um futuro ataque quântico contra um handshake registrado colocaria o tráfego correspondente em risco. Mesmo o ECDHE efêmero, que oferece sigilo futuro contra o comprometimento posterior de uma chave de assinatura de longo prazo, ainda depende da segurança da troca efêmera registrada na rede. Um **handshake híbrido pós-quântico** compatível reduz essa exposição específica no trecho em que os dois pares o negociam. [Roteiro de transição do NIST](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf) · [RFC 9954](https://www.rfc-editor.org/rfc/rfc9954.html)

**Exemplo ilustrativo:** Uma organização de pesquisa transfere resultados de exames e registros de apoio em 2026. Esses registros permanecem confidenciais por **15 anos**, até 2041. Se contratação, substituição, atualizações e testes de implantação levarem **quatro anos**, a implantação termina em 2030.

Compare **o tempo de confidencialidade dos dados mais o prazo da migração** com o tempo incerto até um ataque prático. Uma aquisição demorada e dados de longa duração tornam mais valioso começar cedo. [NIST IR 8547, cronograma da migração](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

| Dados ou ativo | Pergunta inicial |
|---|---|
| **Registros de pacientes ou pesquisas** | Por quanto tempo uma transferência registrada ainda revelaria informações confidenciais? |
| **Backups e exportações** | Qual mecanismo de chave pública protege as chaves AES armazenadas e quem guarda cópias antigas? |
| **Firmware e confiança no boot** | Por quanto tempo os dispositivos implantados aceitarão a raiz de assinatura atual e como receberão uma nova? |
| **Conteúdo público de curta duração** | Qual sessão transporta credenciais ou tráfego administrativo autenticado junto com o material público? |

### Assinaturas têm outro prazo

Uma **chave de assinatura** protege integridade e origem. Quando um atacante dispõe de uma forma prática de recuperar ou imitar a operação privada de assinatura a partir da chave pública, um verificador vulnerável pode aceitar uma imagem de firmware ou um certificado falsos. Dispositivos que continuarão em uso por uma década precisam de um caminho prático para instalar novos algoritmos de verificação e âncoras de confiança. Dê atenção às assinaturas de firmware atuais mesmo quando o firmware não contém dados privados. [Roteiro de transição do NIST](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf) · [Centro de recursos pós-quânticos da NSA](https://www.nsa.gov/Cybersecurity/Post-Quantum-Cryptography-Resource-Hub/)

**Exemplo passo a passo:** Uma frota verifica o firmware com uma chave fixa no carregador de inicialização de primeiro estágio. Instalar um novo signatário no servidor de compilação muda a próxima assinatura, mas a frota ainda precisa de um verificador e uma âncora de confiança compatíveis. Projete e teste **a atualização do verificador antes de desativar o signatário antigo**. Mantenha pacotes de recuperação assinados e verifique o comportamento de reversão, inclusive o que ocorre quando um dispositivo perde vários ciclos de atualização.

{{< youtube id="TRp1TyHHvoI" title="Did AI Just Crack Encryption?" enable="true" >}}

## Os padrões do NIST e o que cada um substitui

**FIPS 203** especifica ML-KEM, um **mecanismo de encapsulamento de chaves** baseado em reticulados modulares. Uma parte usa a chave pública de encapsulamento do par para criar um texto cifrado e um segredo compartilhado. O par recupera o mesmo segredo com sua chave privada de desencapsulamento. Um protocolo autenticado deriva então chaves de tráfego do material compartilhado e usa criptografia simétrica para os dados do aplicativo. [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) · [NIST SP 800-227, recomendações para KEMs](https://csrc.nist.gov/pubs/sp/800/227/final)

| Conjunto de parâmetros ML-KEM | Chave de encapsulamento | Texto cifrado |
|---|---:|---:|
| **ML-KEM-512** | 800 bytes | 768 bytes |
| **ML-KEM-768** | 1.184 bytes | 1.088 bytes |
| **ML-KEM-1024** | 1.568 bytes | 1.568 bytes |

*Os três conjuntos geram um segredo compartilhado de 32 bytes. O NIST recomenda ML-KEM-768 como padrão geral no IR 8547. Siga o perfil especificado quando um contrato ou política aplicável exigir outro conjunto.* [FIPS 203, Tabela 3](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.203.pdf) · [NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

**FIPS 204** especifica ML-DSA para assinaturas. Um signatário usa uma chave privada e publica uma assinatura. Um verificador usa a chave pública para conferir os bytes assinados. **FIPS 205** especifica SLH-DSA, que oferece diversidade baseada em hash com assinaturas maiores. Escolha com base na política, no tamanho da assinatura, no desempenho de assinatura e verificação, no modelo de confiança e na disponibilidade da implementação. [FIPS 204](https://csrc.nist.gov/pubs/fips/204/final) · [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)

| Conjunto de parâmetros ML-DSA | Chave pública | Assinatura |
|---|---:|---:|
| **ML-DSA-44** | 1.312 bytes | 2.420 bytes |
| **ML-DSA-65** | 1.952 bytes | 3.309 bytes |
| **ML-DSA-87** | 2.592 bytes | 4.627 bytes |

*Esses tamanhos cobrem chaves e assinaturas brutas. Certificados e codificações de protocolo acrescentam bytes.* [FIPS 204, Tabela 2](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.204.pdf) · [RFC 9881, identificadores de certificado ML-DSA](https://www.rfc-editor.org/rfc/rfc9881.html) · [RFC 9909, identificadores de certificado SLH-DSA](https://www.rfc-editor.org/rfc/rfc9909.html)

A **diversidade de algoritmos** importa porque um novo resultado sobre reticulados estruturados pode afetar mais de um membro de uma família de algoritmos implantada. O NIST selecionou o **HQC**, um KEM baseado em códigos, para padronização como futura alternativa ao ML-KEM. O anúncio da seleção é uma etapa rumo a um padrão. Para compras de produção, use os padrões publicados e as opções validadas permitidas pela sua política. [Seleção do HQC pelo NIST](https://www.nist.gov/news-events/news/2025/03/nist-selects-hqc-fifth-algorithm-post-quantum-encryption) · [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final)

## TLS híbrido, SSH, VPNs e suporte a certificados

### O que o TLS híbrido protege

**A RFC 10024** define três grupos híbridos de acordo de chaves para TLS 1.3. O `X25519MLKEM768`, implantado com frequência, combina Diffie-Hellman efêmero X25519 com ML-KEM-768. O TLS incorpora os dois segredos usando a construção descrita na RFC 9954. A proteção pretendida continua válida se um componente falhar, desde que o outro permaneça seguro e o protocolo e a implementação atendam às suas premissas. Ainda é necessário testar uma política de fallback híbrido. Uma conexão que seleciona somente X25519 não inclui a contribuição do ML-KEM. [RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html) · [RFC 9954](https://www.rfc-editor.org/rfc/rfc9954.html) · [RFC 9794, terminologia híbrida](https://www.rfc-editor.org/rfc/rfc9794.html)

**O estabelecimento de chaves e a autenticação são negociados separadamente.** Um serviço que usa certificado baseado em RSA ainda se beneficia do estabelecimento híbrido de chaves contra a gravação passiva da sessão. Uma assinatura clássica do handshake ou a cadeia de certificados continua relevante ao avaliar um atacante futuro que interage com a conexão ou se passa por um servidor. Registre o grupo negociado, a assinatura do handshake e a cadeia de certificados em campos distintos. [TLS 1.3, RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html)

{{< figure src="tls-hybrid-key-share-bytes.webp" alt="Gráfico que compara shares X25519 de 32 bytes com shares X25519MLKEM768 de 1.216 bytes para clientes e 1.120 bytes para servidores" >}}

| Grupo de troca de chaves TLS | Share do cliente | Share do servidor |
|---|---:|---:|
| **X25519** | 32 bytes | 32 bytes |
| **X25519MLKEM768** | 1.216 bytes | 1.120 bytes |
| **SecP256r1MLKEM768** | 1.249 bytes | 1.153 bytes |
| **SecP384r1MLKEM1024** | 1.665 bytes | 1.665 bytes |

*A comparação usa os comprimentos brutos dos dados de key share.* O híbrido X25519 acrescenta **1.184 bytes no cliente** e **1.088 bytes no servidor** em relação ao share X25519 simples. Extensões, outros shares oferecidos, cadeias de certificados e cabeçalhos de transporte acrescentam custos. [Codificação de key share do TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html) · [RFC 10024, tamanhos de shares híbridos](https://www.rfc-editor.org/rfc/rfc10024.html)

### Onde a implantação falha

**O tamanho da conexão e a latência** precisam de medições separadas. Um ClientHello maior às vezes ocupa vários segmentos TCP. No QUIC, o tamanho do hello interage com o tamanho dos datagramas UDP e o limite de amplificação do servidor antes da validação do endereço. Proxies antigos ou equipamentos de inspeção podem tratar incorretamente mensagens maiores ou grupos desconhecidos. Meça **taxa de sucesso, grupo negociado, latência do handshake, novas tentativas e CPU** em links comuns e restritos. Um share maior, por si só, não informa o custo de ida e volta nem a vazão sustentada. [Transporte QUIC, RFC 9000](https://www.rfc-editor.org/rfc/rfc9000.html) · [TLS para QUIC, RFC 9001](https://www.rfc-editor.org/rfc/rfc9001.html)

Teste **sessões completas e retomadas** separadamente. Inclua também 0-RTT se o serviço aceitar dados antecipados. Esses dados usam chaves derivadas da chave pré-compartilhada antes de o servidor contribuir com um share novo. Um handshake completo com grupo híbrido mostra qual troca protegeu o handshake completo. Avalie separadamente o modo de retomada ao medir a cobertura. [TLS 1.3, handshake completo, retomada e 0-RTT](https://www.rfc-editor.org/rfc/rfc9846.html)

**O OpenSSL 3.5** introduziu suporte a ML-KEM, ML-DSA e SLH-DSA e mudou o comportamento TLS padrão para preferir grupos híbridos. As notas de versão do OpenSSL dizem que `X25519MLKEM768` e `X25519` são oferecidos por padrão. Um aplicativo pode incluir sua própria biblioteca, fixar a lista de grupos, carregar outro provider ou encerrar conexões em um proxy. Verifique o resultado do serviço em execução para conexões representativas. [Notas de versão do OpenSSL 3.5](https://www.openssl-library.org/news/openssl-3.5-notes/) · [Documentação de grupos compatíveis do OpenSSL](https://docs.openssl.org/3.5/man3/SSL_CTX_set1_curves/)

**O suporte do navegador é apenas metade de uma implantação TLS.** O Chrome 131 deixou o híbrido Kyber preliminar e adotou a variante final do ML-KEM, com outro identificador de grupo TLS. Em 3 de dezembro de 2026, a Mozilla informou proteção pós-quântica em **52% dos handshakes TLS iniciados pelo Firefox** e apontou a adoção limitada pelos servidores como obstáculo. Meça em seu próprio serviço a proporção de sessões que negociam estabelecimento híbrido de chaves. [Transição do Chrome para ML-KEM](https://security.googleblog.com/2024/09/a-new-path-for-kyber-on-web.html) · [Atualização da implantação pós-quântica da Mozilla](https://blog.mozilla.org/en/mozilla/post-quantum-transition/)

**O OpenSSH 9.9** adicionou `mlkem768x25519-sha256`, e a versão **10.0** tornou esse esquema a escolha padrão. Os dois pares ainda precisam de configuração compatível. O OpenSSH **10.1** avisa por padrão quando a troca de chaves selecionada não oferece proteção pós-quântica. [Suporte pós-quântico do OpenSSH](https://www.openssh.org/pq.html) · [RFC 10042, especificação informativa da troca híbrida de chaves SSH](https://www.rfc-editor.org/rfc/rfc10042.html)

Verifique separadamente a **autenticação de hosts e usuários SSH**. O OpenSSH 10.6 habilitou o algoritmo híbrido de assinatura `ssh-mldsa44-ed25519`, e o 10.6p2 permitiu seu uso como algoritmo de assinatura de CA autorizado. Atualizar somente a troca de chaves mantém a configuração existente de confiança para hosts e usuários. [Notas de versão do OpenSSH 10.6 e 10.6p2](https://www.openssh.org/releasenotes.html#10.6p2)

**Implantações de VPN** exigem verificações separadas para o protocolo e os pares exatos. O IKEv2 tem uma estrutura para várias trocas de chaves e outra extensão para combinar uma chave pré-compartilhada pós-quântica. Essas RFCs descrevem recursos do protocolo. O gateway, o cliente, o provisionamento, os algoritmos selecionados, a aceleração por hardware e o módulo criptográfico específico da plataforma determinam quais opções a VPN oferece. [RFC 9370, várias trocas de chaves IKEv2](https://www.rfc-editor.org/rfc/rfc9370.html) · [RFC 8784, chaves pré-compartilhadas pós-quânticas IKEv2](https://www.rfc-editor.org/rfc/rfc8784.html)

{{< youtube id="lpC1oMiHrYw" title="The NSA Just Issued an Urgent Warning About Encryption…" enable="true" >}}

### Um endpoint com aparência segura pode esconder um trecho clássico

**Exemplo:** Um portal de benefícios negocia TLS híbrido do navegador até uma borda CDN. A CDN encerra a conexão do navegador e abre outra conexão com a origem do portal. Uma gravação da sessão entre borda e origem, se usar apenas ECDHE clássico, continuará vulnerável à descriptografia futura caso um atacante obtenha os recursos quânticos necessários. Verifique as configurações da borda e da origem. Inclua também tráfego de banco de dados, backups e outros caminhos posteriores conforme necessário. [Configurações de TLS de origem da Cloudflare](https://developers.cloudflare.com/ssl/post-quantum-cryptography/pqc-to-origin/) · [TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)

{{< figure src="post-quantum-edge-to-origin.webp" alt="Diagrama que mostra sessões TLS separadas entre navegador e borda e entre borda e origem, sendo que somente a primeira negocia estabelecimento híbrido de chaves" >}}

### O suporte a certificados exige uma migração própria

**Identificadores de algoritmo X.509** permitem que o software codifique e reconheça o algoritmo de um certificado. A RFC 9881 define identificadores para ML-DSA, a RFC 9909 cobre SLH-DSA e a RFC 9935 cobre chaves ML-KEM usadas para encapsular chaves. Um identificador publicado é apenas uma parte. Políticas de emissão, repositórios de confiança, ferramentas de CA, partes confiantes, verificação de revogação, infraestrutura de testes e clientes em sistemas operacionais antigos definem o alcance real da implantação. Demonstre inscrição, renovação, revogação e recuperação em toda a frota real antes de exigir um novo perfil de certificado. [RFC 9881](https://www.rfc-editor.org/rfc/rfc9881.html) · [RFC 9909](https://www.rfc-editor.org/rfc/rfc9909.html) · [RFC 9935](https://www.rfc-editor.org/rfc/rfc9935.html)

## Por que a validação FIPS 140-3 demora mais que o suporte de software

**O FIPS 203 tornou-se final em agosto de 2024.** Suporte na biblioteca, certificado de validação do módulo que cobre a implementação e suporte do produto em uma configuração aprovada são etapas distintas. Se a política exige as três, a data de implantação será determinada pela última delas. [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) · [FIPS 140-3](https://csrc.nist.gov/pubs/fips/140-3/final) · [NIST CMVP](https://csrc.nist.gov/projects/cryptographic-module-validation-program)

| Evidência | O que ela informa |
|---|---|
| **FIPS 203, 204 ou 205** | Algoritmo e conjuntos de parâmetros padronizados pelo NIST |
| **Cryptographic Algorithm Validation Program (CAVP)** | A implementação do algoritmo testada atende aos requisitos aplicáveis |
| **Certificado de módulo CMVP** | Um módulo criptográfico definido cumpriu os requisitos FIPS 140 nas condições documentadas |
| **Guia de configuração do fornecedor e evidência em execução** | A versão do produto está vinculada ao módulo e realiza a operação exigida na configuração aprovada |

**Os limites do módulo** explicam boa parte da diferença. Um laboratório examina um módulo específico, inclusive funções, serviços, gerenciamento de parâmetros de segurança sensíveis, autotestes e ambiente operacional. O Cryptographic Module Validation Program analisa a submissão do laboratório. Um certificado pode conter ressalvas, cobrir apenas certas versões ou listar um serviço que o aplicativo consumidor nunca chama. A **Security Policy** do módulo informa as condições de implantação. A documentação de integração do fornecedor deve explicar como o produto as atende. [NIST CAVP](https://csrc.nist.gov/projects/cryptographic-algorithm-validation-program) · [Manual de gestão CMVP](https://csrc.nist.gov/Projects/cryptographic-module-validation-program/cmvp-fips-140-3-management-manual)

**O identificador do grupo híbrido importa no modo aprovado.** A RFC 10024 coloca primeiro o segredo compartilhado ML-KEM em `X25519MLKEM768`. Em `SecP256r1MLKEM768` e `SecP384r1MLKEM1024`, o segredo ECDHE vem primeiro. A derivação híbrida aprovada descrita na RFC exige uma implementação certificada para o primeiro esquema. Verifique a política de segurança do módulo e outros requisitos da organização para os dois componentes. [RFC 10024, Seção 5](https://www.rfc-editor.org/rfc/rfc10024.html#section-5)

### O que as datas públicas mostram

**O OpenSSL 3.5** lançou suporte a PQC em abril de 2025. O **certificado #5586 do OpenSSL FIPS Provider 3.5.9** do NIST informa como data inicial de validação **13 de novembro de 2026** e lista serviços aprovados para ML-KEM, ML-DSA e SLH-DSA. Cerca de 19 meses separam a versão inicial da biblioteca e esse certificado de módulo. Para atribuir esse intervalo, são necessárias evidências distintas sobre desenvolvimento do fornecedor, testes de laboratório e duração da análise no CMVP. [Anúncio da versão OpenSSL 3.5](https://www.openssl-library.org/post/2025-04-08-openssl-35-final-release/) · [Certificado CMVP #5586](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5586) · [Política de segurança do módulo](https://csrc.nist.gov/CSRC/media/projects/cryptographic-module-validation-program/documents/security-policies/140sp5586.pdf)

O **Sansec HSM Cryptographic Module, certificado #5503**, indica a data inicial de validação de **25 de agosto de 2026** e lista operações aprovadas para essas três famílias de algoritmos. Na aquisição, é preciso encontrar um módulo validado que cubra a **operação, integração e ambiente exatos** de que o produto precisa. Por exemplo, uma operação de assinatura aprovada em um HSM ainda exige uma autoridade certificadora compatível e suporte suficiente do aplicativo. [Certificado CMVP #5503](https://csrc.nist.gov/projects/cryptographic-module-validation-program/certificate/5503)

O NIST usou um **programa de validação provisória com prazo limitado** para submissões antigas elegíveis, com expiração do certificado após dois anos e um processo de acompanhamento definido. O prazo original para submissões era anterior a 1º de janeiro de 2024, e o prazo de notificação era anterior a 1º de outubro de 2024. Um novo módulo PQC em 2026 precisa seguir o caminho atual previsto pelas regras CMVP aplicáveis. Peça aos fornecedores o certificado ou status real, o escopo esperado e a plataforma-alvo. [Transições programáticas do CMVP](https://csrc.nist.gov/projects/cryptographic-module-validation-program/programmatic-transitions) · [Módulos em processo](https://csrc.nist.gov/projects/cryptographic-module-validation-program/modules-in-process/modules-in-process-list)

{{< figure src="pqc-module-to-production-dependencies.webp" alt="Diagrama que conecta um padrão de algoritmo, uma implementação testada, um certificado de módulo, a integração ao produto e uma conexão de produção negociada" >}}

### O que perguntar ao fornecedor antes de comprar

1. **Identifique a compilação exata.** Peça a compilação do produto, a versão do módulo criptográfico, o número do certificado e as plataformas cobertas pela política de segurança.
2. **Verifique o serviço específico.** Pergunte quais operações aprovadas cobrem encapsulamento e desencapsulamento ML-KEM, estabelecimento de chaves no grupo híbrido escolhido ou assinatura e verificação.
3. **Peça prova em execução.** Pergunte como conferir o modo aprovado e o grupo negociado. Verifique os dois pontos de extremidade e qualquer terminador TLS intermediário.
4. **Revise as ressalvas.** Confirme restrições relevantes sobre fontes de entropia, chaves externas, conjuntos de parâmetros, ambientes operacionais aprovados e atualizações.
5. **Planeje atrasos.** Se a combinação exigida ainda estiver em processo, registre uma dependência de aquisição ou implantação. Use uma configuração compatível em produção e prepare testes de compatibilidade quando sua política permitir.

**Exemplo:** Um cliente regulamentado exige FIPS 140-3 para um gateway. O fornecedor mostra o certificado de outra compilação do módulo e uma captura de tela de negociação híbrida em uma versão de teste. Peça o certificado e a política de segurança da **compilação de produção fornecida ao cliente** e verifique o serviço híbrido real no modo aprovado.

## O que os prazos governamentais significam em dezembro de 2026

O **NIST IR 8547 final** programa a descontinuação, depois de **2030**, de esquemas especificados de assinatura e estabelecimento de chaves vulneráveis a computadores quânticos. A desautorização nos padrões e diretrizes do NIST ocorre depois de **2035**. O relatório estabelece metas anteriores para sistemas federais de prioridade mais alta. Use essas datas para planejar a transição de padrões. Elas não preveem quando um ataque quântico se tornará prático. [NIST IR 8547 final](https://csrc.nist.gov/pubs/ir/8547/final)

**A Ordem Executiva 14412 e o OMB M-26-15** definem um cronograma federal dos EUA mais apertado. A ordem estabelece 31 de dezembro de **2030** para estabelecimento pós-quântico de chaves e 31 de dezembro de **2031** para assinaturas digitais pós-quânticas em ativos federais de alto valor e sistemas de alto impacto. O memorando do OMB implementa a migração nos sistemas abrangidos e exclui sistemas de segurança nacional. Antes de usar qualquer data em um plano de aquisição ou correção, verifique qual autoridade se aplica. [Ordem Executiva 14412](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/) · [OMB M-26-15](https://www.whitehouse.gov/wp-content/uploads/2026/06/m-26-15-execution-of-the-migration-to-post-quantum-cryptography.pdf)

A Seção 6 da ordem também instrui o NIST a **revisar os processos CMVP para acelerar a validação** dentro de 180 dias de 22 de junho de 2026. A instrução para acelerar a validação não elimina a dependência do projeto enquanto o certificado do módulo necessário e a configuração do produto não estiverem disponíveis. [Ordem Executiva 14412, Seção 6](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/)

**Sistemas de Segurança Nacional** seguem as orientações aplicáveis da NSA e do CNSS, incluindo CNSA 2.0 para usos abrangidos. Em **2 de dezembro de 2026**, a NSA pediu que proprietários, operadores e fornecedores de NSS acelerassem imediatamente a migração. As orientações destacam inventários criptográficos, dependências de TLS e confiança, aquisições, produtos validados e suporte a futuras mudanças de algoritmo. Outras organizações devem definir datas com base em contratos, regulamentos e prazo de confidencialidade dos dados. [Comunicado da NSA de dezembro de 2026](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/) · [Centro de recursos PQC da NSA](https://www.nsa.gov/Cybersecurity/Post-Quantum-Cryptography-Resource-Hub/)

{{< youtube id="8cGDQRjm8xE" title="Tech giants, NSA issue urgent encryption warning" enable="true" >}}

## O que as pesquisas recentes significam para a segurança em geral

### O que a IA mudou sobre a ameaça ao RSA

**A IA já ajuda pesquisadores a buscar circuitos melhores.** Um preprint de novembro de 2026 de Li e colegas usa um LLM para procurar projetos aprimorados para a aritmética quântica do algoritmo de Shor. A equipe estima um circuito RSA-2048 com menos de um bilhão de operações Toffoli, um tipo de porta quântica que usa para contabilizar o custo do circuito. O trabalho verifica componentes do projeto e estima o trabalho lógico. Não relata a execução do circuito completo nem a recuperação de uma chave RSA-2048 real. [Li e colegas, compilação quântica RSA-2048](https://arxiv.org/abs/2611.31158)

**A pesquisa assistida por IA pode reduzir os recursos quânticos necessários ou ajudar a encontrar um atalho clássico.** O segundo resultado mudaria a ameaça mesmo sem um computador quântico. Na avaliação de 3 de dezembro, a BSI da Alemanha não encontrou ameaça imediata e generalizada à criptografia normalmente implantada com base nas informações disponíveis. A agência alertou que os avanços em matemática assistida por IA podem encurtar os cronogramas de migração existentes. Para uma alegação de quebra do RSA, procure um módulo representativo de 2.048 bits, fatores verificados de forma independente ou demonstração equivalente válida, e custo declarado. Chaves geradas de forma fraca e casos de teste reduzidos respondem a perguntas mais restritas. [Avaliação de risco da BSI](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/261203_Umstieg_quantensichere_Kryptografie.html)

O mesmo limite de evidência se aplica a outros elementos criptográficos. A Anthropic relatou um ataque aprimorado contra **sete das dez rodadas do AES-128** em julho de 2026. O AES-128 completo usa as dez. Separadamente, o NCSC do Reino Unido não encontrou ameaça prática ao **ML-KEM ou ML-DSA** padronizado em trabalhos teóricos recentes sobre problemas de reticulados e manteve sua orientação de migração. Antes de mudar uma decisão de produção, leia qual algoritmo, parâmetros e modelo de computação foram afetados. [Pesquisa da Anthropic sobre AES com rodadas reduzidas](https://www.anthropic.com/research/discovering-cryptographic-weaknesses) · [Avaliação do NCSC britânico sobre pesquisa pós-quântica](https://www.ncsc.gov.uk/news/ncsc-statement-on-recent-post-quantum-cryptography-research)

### E se P fosse igual a NP?

**P versus NP é uma questão em aberto sobre computação clássica.** Em termos gerais, P inclui problemas de decisão que têm soluções em tempo polinomial. NP inclui problemas cujas soluções propostas podem ser verificadas em tempo polinomial. O problema de decisão da fatoração pergunta se um número tem um fator não trivial até determinado limite. É fácil conferir um fator proposto por divisão. Um método eficiente para responder a essas perguntas de sim ou não também permitiria reduzir os limites até encontrar um fator. [Clay Mathematics Institute, P versus NP](https://www.claymath.org/millennium/p-vs-np/) · [Enunciado formal do problema por Stephen Cook](https://www.claymath.org/wp-content/uploads/2022/06/pvsnp.pdf)

**Um resultado construtivo e prático de P = NP teria consequências além do RSA.** Uma busca geral eficiente também ameaçaria outras hipóteses de chave pública e chaves simétricas, pois é fácil conferir uma chave candidata com texto claro e cifrado conhecidos. Tempo polinomial, por si só, não informa um tempo de execução prático nos tamanhos de parâmetros comuns. Uma prova de P ≠ NP estabeleceria uma separação no pior caso, mas ainda permitiria fatoração eficiente ou ataques a problemas criptográficos específicos. O algoritmo de Shor já mostra por que a ameaça quântica ao RSA não depende da resolução dessa questão clássica. [Clay Mathematics Institute, P versus NP](https://www.claymath.org/millennium/p-vs-np/) · [Goldreich sobre complexidade em criptografia](https://www.wisdom.weizmann.ac.il/~oded/PDF/cc-cry.pdf) · [Artigo original de Shor](https://arxiv.org/abs/quant-ph/9508027)

**A segurança depende de um inventário que atravesse os limites organizacionais.** Uma transação comercial pode passar por navegadores, gateways gerenciados, SaaS de terceiros e armazenamento. Versões de navegadores, serviços gerenciados e equipamentos de rede seguem cronogramas distintos. Registre o responsável e as evidências em cada limite, e inclua marcos de renovação e substituição nos contratos com fornecedores.

**Agilidade de algoritmos precisa de uma definição operacional.** Uma lista configurável de algoritmos ajuda quando surge um novo primitivo. A frota também precisa de capacidade, bibliotecas, âncoras de confiança, monitoramento e processo de recuperação para migrar com segurança. Defina agilidade como **capacidade demonstrada de testar, implantar, medir e reverter para um perfil novo e aprovado**. Mantenha algoritmos antigos apenas onde a política permitir e documente a data de encerramento das exceções. Um sinalizador de recurso sem evidência de implantação é um indicador fraco de prontidão. [Roteiro de transição do NIST](https://csrc.nist.gov/pubs/ir/8547/final) · [Centro de recursos PQC da NSA](https://www.nsa.gov/Cybersecurity/Post-Quantum-Cryptography-Resource-Hub/)

**A concentração cria urgência sem exigir uma substituição apressada.** O estabelecimento híbrido de chaves ajuda a reduzir a exposição a uma fraqueza inesperada. Abordagens matemáticas independentes, como assinaturas baseadas em hash, também dão mais opções aos defensores quando as políticas e os limites dos produtos permitem. Alterar várias dependências de confiança ao mesmo tempo aumenta o risco de interrupção. Migre por caminho de rede e cadeia de verificação validados, mantendo a responsabilidade por cada exceção. [RFC 9954](https://www.rfc-editor.org/rfc/rfc9954.html) · [FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)

{{< youtube id="1rQEGKjcVEM" title="Bank Encryption is Not Broken! - Computerphile" enable="true" >}}

## Um plano de implantação com verificações mensuráveis

### 1. Faça o inventário das decisões criptográficas

Registre **cada ponto de extremidade compatível, cliente, protocolo, biblioteca criptográfica, cadeia de certificados, signatário, armazenamento de chaves, limite do módulo e prazo de confidencialidade dos dados**. Inclua tarefas fora do tráfego interativo, como exportações em lote, contas de serviço, backups offline, integração de dispositivos e recuperação de desastres. Identifique quem decide qual perfil criptográfico cada caminho usa. Colete uma linha de base antes de alterar os padrões. [NIST IR 8547](https://csrc.nist.gov/pubs/ir/8547/final) · [Orientação do OMB M-26-15 sobre inventário e migração](https://www.whitehouse.gov/wp-content/uploads/2026/06/m-26-15-execution-of-the-migration-to-post-quantum-cryptography.pdf)

### 2. Faça um piloto de confidencialidade híbrida em um caminho controlado

Escolha um serviço com **tráfego confidencial de longa duração e pontos de extremidade sob seu controle**. Observe se um cliente e servidor representativos negociam o grupo esperado e confira cada trecho TLS. Acrescente ao mesmo teste um cliente antigo, um link restrito e um intermediário. Registre o grupo, taxa de sucesso, tempo p95 do handshake, falhas e comportamento de recuperação. Identifique o que foi medido e em quais versões de software. Teste separadamente a configuração aprovada quando necessário. [RFC 10024](https://www.rfc-editor.org/rfc/rfc10024.html)

### 3. Teste confiança e assinatura separadamente

Liste os **signatários e verificadores** de certificados, software, firmware, boot, repositórios de pacotes e registros assinados internamente. Teste novas assinaturas em um ambiente de preparação em todos os verificadores previstos, incluindo hardware antigo e ferramentas de recuperação offline. Defina um plano de transição para chaves, âncoras de confiança e objetos assinados históricos. Para assinaturas baseadas em hash com estado, siga os requisitos de gerenciamento de estado aplicáveis ou use uma alternativa aprovada adequada ao fluxo de trabalho. [NIST SP 800-208](https://csrc.nist.gov/pubs/sp/800/208/final) · [NIST IR 8547](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)

### 4. Defina um plano de saída para software sem suporte

Para cada dependência sem suporte, acompanhe **responsável, marco do fornecedor, impacto na política, dados afetados e data de substituição**. Defina um prazo e um motivo mensurável para encerrar cada exceção. Uma fronteira criptográfica fixa em um produto com vários anos de vida útil é prioridade de aquisição.

| Verificação de migração | Evidência a coletar |
|---|---|
| **Interoperabilidade** | Resultados que mostram o grupo ou assinatura selecionado em cada par de pares necessário |
| **Desempenho** | Sucesso de conexão antes e depois, latência p95, novas tentativas, CPU e comportamento de transporte relevante |
| **Conformidade** | Certificado ativo exato, política de segurança, serviço, ambiente operacional e resultado do modo aprovado |
| **Continuidade da confiança** | Inscrição, renovação, revogação, recuperação de firmware e reversão verificados |
| **Exceções legadas** | Responsável identificado, perfil alternativo permitido, escopo e data de retirada |

**Próximo passo:** Escolha o caminho de rede que transporta seus dados confidenciais de maior duração. Encontre o grupo ativo de estabelecimento de chaves em cada trecho. Se o caminho ainda for clássico, descubra se o primeiro obstáculo é um par, configuração do produto, protocolo ou requisito de validação. Mantenha a migração de assinaturas e âncoras de confiança em um cronograma paralelo. Os dois planos precisam de evidências do sistema em execução antes de serem encerrados.

Para entender o hardware e o modelo computacional, leia a [visão geral sobre computação quântica e cibersegurança](/articles/the-future-of-quantum-computing-in-cybersecurity/).

## Referências

### Padrões, validação e política de migração do NIST

- [FIPS 203, encapsulamento de chaves ML-KEM](https://csrc.nist.gov/pubs/fips/203/final)
- [FIPS 204, assinaturas digitais ML-DSA](https://csrc.nist.gov/pubs/fips/204/final)
- [FIPS 205, assinaturas digitais SLH-DSA](https://csrc.nist.gov/pubs/fips/205/final)
- [FIPS 140-3, security requirements for cryptographic modules](https://csrc.nist.gov/pubs/fips/140-3/final)
- [NIST SP 800-227, recommendations for key-encapsulation mechanisms](https://csrc.nist.gov/pubs/sp/800/227/final)
- [Final NIST IR 8547, transition to post-quantum cryptography standards](https://csrc.nist.gov/pubs/ir/8547/final)
- [NIST CMVP validated module search](https://csrc.nist.gov/projects/cryptographic-module-validation-program/validated-modules/search)
- [Executive Order 14412, securing the nation against advanced cryptographic attacks](https://www.whitehouse.gov/presidential-actions/2026/06/securing-the-nation-against-advanced-cryptographic-attacks/)
- [OMB M-26-15, execution of the migration to post-quantum cryptography](https://www.whitehouse.gov/wp-content/uploads/2026/06/m-26-15-execution-of-the-migration-to-post-quantum-cryptography.pdf)

### Padrões da Internet

- [RFC 9846, TLS 1.3](https://www.rfc-editor.org/rfc/rfc9846.html)
- [RFC 9954, hybrid key exchange in TLS 1.3](https://www.rfc-editor.org/rfc/rfc9954.html)
- [RFC 10024, post-quantum and traditional hybrid TLS groups](https://www.rfc-editor.org/rfc/rfc10024.html)
- [RFC 10042, ML-KEM and traditional hybrid SSH key exchange](https://www.rfc-editor.org/rfc/rfc10042.html)
- [RFC 9881, ML-DSA para X.509](https://www.rfc-editor.org/rfc/rfc9881.html)
- [RFC 9909, SLH-DSA para X.509](https://www.rfc-editor.org/rfc/rfc9909.html)
- [RFC 9935, ML-KEM para X.509](https://www.rfc-editor.org/rfc/rfc9935.html)

### Hardware quântico e criptoanálise

- [Shor's polynomial-time quantum algorithms for factoring and discrete logarithms](https://arxiv.org/abs/quant-ph/9508027)
- [Gidney's estimate for factoring RSA-2048](https://research.google/pubs/how-to-factor-2048-bit-rsa-integers-with-less-than-a-million-noisy-qubits/)
- [Pappalardo e colaboradores, estimativas de recursos para fatorar RSA-2048 com qubits do tipo cat](https://arxiv.org/abs/2610.37839v2)
- [Brown e colaboradores, decodificação de erros em tempo real em um processador quântico](https://arxiv.org/abs/2612.02257)
- [Li e colaboradores, compilação assistida por IA para fatorar RSA-2048](https://arxiv.org/abs/2611.31158)
- [Clay Mathematics Institute, P vs. NP](https://www.claymath.org/millennium/p-vs-np/)

### Para assistir depois

- [Did AI Just Crack Encryption?](https://www.youtube.com/watch?v=TRp1TyHHvoI)
- [Tech giants, NSA issue URGENT encryption warning: 'DO NOT IGNORE THIS'](https://www.youtube.com/watch?v=8cGDQRjm8xE)
- [The NSA Just Issued an Urgent Warning About Encryption…](https://www.youtube.com/watch?v=lpC1oMiHrYw)
- [Bank Encryption is Not Broken! - Computerphile](https://www.youtube.com/watch?v=1rQEGKjcVEM)
