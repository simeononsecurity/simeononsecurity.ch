---
title: "Proteja as suas aplicações Web com OWASP ASVS"
date: 2023-04-03
lastmod: 2027-01-01
toc: true
draft: false
description: "Use o OWASP ASVS para organizar requisitos de segurança, testes e evidências de verificação de aplicações Web."
tags: ["segurança de aplicações Web", "OWASP", "ASVS", "segurança de aplicações", "normas de segurança", "cibersegurança", "gestão de vulnerabilidades", "programação segura", "testes de penetração", "modelação de ameaças", "controlos de segurança", "avaliação de segurança", "testes de segurança automatizados", "testes de segurança manuais", "ciclo de vida de desenvolvimento seguro", "boas práticas de segurança", "segurança de dados", "gestão de riscos", "conformidade", "segurança da informação"]
cover: "/img/cover/An_armored_shield_featuring_the_letters_ASVS_in_bold.webp"
coverAlt: "Um escudo blindado com as letras ASVS em destaque protege uma aplicação Web representada atrás dele."
coverCaption: ""
---

**Como proteger aplicações Web com o OWASP Application Security Verification Standard**

______

## Introdução

O **OWASP Application Security Verification Standard (ASVS)** é um quadro abrangente para proteger aplicações Web. Define boas práticas e oferece um roteiro claro para que programadores e profissionais de segurança criem e mantenham aplicações Web seguras. Este artigo explica como implementar o ASVS para reforçar a segurança das aplicações.

______

## Compreender o OWASP ASVS

O OWASP ASVS é um projeto comunitário que define um padrão de segurança para aplicações web. O padrão estabelece **três níveis de verificação**. Escolha um nível conforme o risco da aplicação e fixe a versão usada na avaliação. A [versão 5.0.0 do OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) foi publicada em 30 de maio de 2025.

______

## Os três níveis de verificação {#os-quatro-níveis-de-verificação}

### Nível 1: Oportunista

Este nível fornece uma base de segurança para aplicações de baixo risco. Use **testes automatizados de segurança** para encontrar vulnerabilidades comuns e verifique os requisitos aplicáveis que a ferramenta de varredura não consegue avaliar.

### Nível 2: Padrão

O nível 2 cobre uma base ampla de requisitos de segurança de aplicações. Combine **testes manuais de segurança** com a automação quando um requisito precisar de revisão do código, do projeto ou da configuração.

### Nível 3: Avançado

O nível 3 acrescenta **requisitos de alta garantia** para aplicações com maiores necessidades de segurança. Escolha evidências adequadas a cada requisito, como revisão de código, testes de intrusão autorizados ou modelagem de ameaças.

### Evidências para sistemas de alto risco {#nível-4-máximo}

Se a aplicação lida com dados altamente sensíveis ou dá suporte a infraestrutura crítica, documente a verificação dos **requisitos de nível 3** aplicáveis. Registre separadamente verificações extras indicadas na avaliação de risco. Em cada resultado, informe a versão e o identificador do requisito, como **`v5.0.0-1.2.5`**, para orientar a revisão à edição correta.

______

## Implementar o OWASP ASVS na sua aplicação Web

### Passo 1: Determine o perfil de risco da aplicação

Identifique as **ameaças e os riscos** associados à aplicação para escolher o nível de verificação ASVS adequado. Considere o tipo de dados que a aplicação processa, o impacto potencial de uma violação de segurança e os requisitos regulamentares aplicáveis.

### Passo 2: Reveja os requisitos do ASVS

Consulte os requisitos do nível de verificação escolhido. O [repositório do ASVS no GitHub](https://github.com/OWASP/ASVS) apresenta informações detalhadas sobre cada requisito e os controlos de segurança associados.

### Passo 3: Integre a segurança no processo de desenvolvimento

Aplique boas práticas de segurança durante todo o ciclo de desenvolvimento, incluindo desenho, programação, testes e implementação. Use o [OWASP ZAP](https://www.zaproxy.org/) para testes de segurança automatizados e o [OWASP Dependency-Check](https://owasp.org/www-project-dependency-check/) para identificar vulnerabilidades em bibliotecas de terceiros.

### Passo 4: Faça avaliações de segurança

Faça avaliações manuais, como revisões de código e testes de penetração, para validar os controlos de segurança da aplicação. Colabore com profissionais de segurança ou contrate uma empresa externa para uma avaliação completa.

#### Passo 5: Mantenha e melhore a segurança

Monitorize e atualize continuamente a postura de segurança da aplicação. Reveja e atualize regularmente os controlos para responder a novas ameaças e vulnerabilidades.

______

## Conclusão

O OWASP ASVS oferece um quadro sólido para proteger aplicações Web. A sua implementação ajuda a identificar e corrigir vulnerabilidades no início do ciclo de desenvolvimento e a manter a aplicação segura durante toda a sua vida útil. Siga os passos deste artigo para reforçar a segurança das aplicações Web e proteger os dados dos utilizadores.

### Referências

- [OWASP ASVS no GitHub](https://github.com/OWASP/ASVS)
- [OWASP ZAP](https://www.zaproxy.org/)
- [OWASP Dependency-Check](https://owasp.org/www-project-dependency-check/)
- [NIST Special Publication 800-53](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf)
