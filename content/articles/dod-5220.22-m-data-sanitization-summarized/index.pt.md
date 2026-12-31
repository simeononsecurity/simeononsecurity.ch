---
title: "Sobrescrita DoD 5220.22-M e sanitização atual de mídias"
date: 2023-02-12
lastmod: 2026-12-31
toc: true
draft: false
description: "Entenda a sobrescrita DoD 5220.22-M e saiba como escolher e verificar uma técnica atual de sanitização de mídias."
tags: ["DoD 5220.22-M", "Sanitização de mídias", "NISPOM", "NIST SP 800-88", "Sobrescrita de dados", "Segurança dos dados"]
cover: "/img/cover/An_image_of_a_hard_drive_being_securely_erased_using_data.webp"
coverAlt: "Um disco rígido com um símbolo de apagamento seguro de dados"
coverCaption: ""
---

Sua ferramenta de apagamento de discos oferece o perfil **DoD 5220.22-M**. Você deve usá-lo antes de liberar uma unidade desativada? O nome identifica um perfil histórico de sobrescrita. Escolha uma técnica com base no dispositivo, na sensibilidade dos dados, no destino da unidade e nas regras aplicáveis à mídia. A [NIST SP 800-88 Rev. 2](https://csrc.nist.gov/pubs/sp/800/88/r2/final) apresenta o modelo atual de sanitização de mídias.

{{< section-alias "o-que-é-a-especificação-dod-522022-m" "por-que-a-especificação-dod-522022-m-é-importante" >}}

## O que o nome histórico significava

DoD 5220.22-M era o **Manual Operacional do Programa Nacional de Segurança Industrial (NISPOM)** dos Estados Unidos. Uma antiga matriz de limpeza e sanitização indicava uma sequência de sobrescrita para os discos magnéticos aos quais se aplicava. A sequência gravava um caractere, seu complemento e um caractere aleatório, e depois verificava o resultado. A matriz proibia o método em mídias com informações classificadas como Ultrassecretas. Veja [a matriz histórica do NISPOM, método d](https://allegrosupport.com/products/d522022m.pdf).

O Departamento de Defesa dos Estados Unidos retirou as especificações de sobrescrita do manual em 2006. A atual [regra do NISPOM, 32 CFR parte 117](https://www.ecfr.gov/current/title-32/subtitle-A/chapter-I/subchapter-D/part-117) rege a proteção de informações classificadas no Programa Nacional de Segurança Industrial. Para mídias classificadas abrangidas pela norma, siga os requisitos contratuais aplicáveis e as orientações do órgão de segurança competente. Veja as seções 117.15(g) e 117.18 e [NIST Rev. 2, seção 3.1.1, nota de rodapé 5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf).

{{< section-alias "implementando-a-especificação-dod-522022-m" "como-a-especificação-dod-522022-m-é-utilizada" "exemplos-de-software-de-sanitização-de-dados-em-conformidade-com-dod-522022-m" >}}

## Escolha um método e uma ferramenta atuais

- **Disco rígido magnético (HDD).** Uma sobrescrita aprovada de todo o armazenamento endereçável pelo usuário atende ao método Clear (limpeza) quando a política aceita esse nível. Se a política exigir Purge (purga), escolha uma técnica aprovada com a cobertura necessária para o dispositivo.
- **SSD, unidade flash USB ou cartão de memória.** As passagens comuns de sobrescrita não alcançam áreas de armazenamento que o sistema anfitrião não consegue endereçar. Se Purge for obrigatório, use uma técnica aprovada e compatível com o dispositivo. Se nenhuma técnica Purge aprovada estiver disponível com um resultado verificável, use um método de destruição aprovado.
- **Evidências da ferramenta.** Confira o modelo exato e a interface, as áreas cobertas, os erros relatados e os registros produzidos pela ferramenta. Um perfil do fabricante ou a quantidade de passagens, por si sós, não demonstram conformidade nem sanitização eficaz.

O [guia do NIST Rev. 2 sobre sanitização de mídias](/articles/nist-800-88-ways-of-sanitizing-removable-media/) explica a escolha entre Clear (limpeza), Purge (purga) e Destroy (destruição), incluindo os requisitos do apagamento criptográfico e as normas para dispositivos citadas na revisão 2.

{{< section-alias "conformidade-com-a-especificação-dod-522022-m" "conclusão" >}}

## Verifique o resultado antes de liberar a mídia

Confira o status de conclusão e os erros ou, em caso de destruição, inspecione os restos. Valide o resultado segundo sua política e os dados abrangidos. Registre o dispositivo, o método, a técnica e a ferramenta, o operador, a data, a evidência de verificação, a decisão de validação e o destino da mídia. Mantenha sob custódia controlada os dispositivos cuja sanitização falhou enquanto escolhe outra técnica aprovada ou encaminha o caso à instância responsável. Veja [NIST Rev. 2, seções 4.5–4.6 e apêndice C](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf).

Por exemplo, se sua política exigir Purge antes que uma unidade flash USB deixe a organização, um relatório de sucesso de três passagens de gravação comum pelo sistema anfitrião não atende ao requisito. Sem uma técnica Purge aprovada para o dispositivo, documente a rejeição e use um método de destruição aprovado antes de liberar a unidade da custódia.
