---
title: "NIST SP 800-88 Rev. 2: guia de sanitização de mídias"
date: 2023-02-11
lastmod: 2026-12-31
toc: true
draft: false
description: "Escolha Clear, Purge ou Destroy para HDs, SSDs e mídias flash removíveis. Verifique e documente o resultado."
tags: ["Sanitização de mídias", "NIST SP 800-88", "Discos rígidos", "SSDs", "Pendrives", "Discos ópticos", "Segurança de dados"]
cover: "/img/cover/An_image_of_a_person_holding_a_USB_flash_drive_with_a_shreder.webp"
coverAlt: "Uma pessoa segura um pendrive perto de um triturador"
coverCaption: ""
---

Após uma exclusão comum ou uma formatação rápida, arquivos sensíveis ainda podem ser recuperados de alguns HDs, SSDs e pendrives desativados. Como sanitizar seu dispositivo antes de reutilizá-lo ou descartá-lo? Escolha **Clear, Purge ou Destroy** de acordo com a tecnologia, a sensibilidade dos dados, a destinação e a política da organização. O [NIST SP 800-88 Rev. 2](https://csrc.nist.gov/pubs/sp/800/88/r2/final) substituiu a revisão 1 em setembro de 2025.

{{< section-alias "por-que-sanitizar-mídias-removíveis" "tipos-de-destruição-da-nist-800-88-revision-1" "destruição-física" "clear" "purge" >}}

## Limpeza, purga e destruição

- **Limpeza (Clear).** Aplica técnicas lógicas a todos os locais de armazenamento endereçáveis pelo usuário. O objetivo é impedir a recuperação simples e não invasiva pela interface disponível ao usuário.
- **Purga (Purge).** Torna inviável a recuperação com técnicas laboratoriais de última geração e mantém a mídia potencialmente reutilizável. Prefira a purga quando for possível. Conforme o dispositivo, a técnica aprovada pode usar um comando específico de sobrescrita, apagamento de blocos ou apagamento criptográfico. Repetir a sobrescrita a partir do computador não transforma limpeza em purga.
- **Destruição (Destroy).** Torna inviável a recuperação com técnicas laboratoriais de última geração e impede a reutilização para armazenamento. Use equipamentos aprovados e um processo adequado à mídia.

A Rev. 2 estabelece a estrutura de decisão e avaliação. Para técnicas específicas de cada dispositivo, consulte a [IEEE 2883](https://standards.ieee.org/ieee/2883/10277/) ou outra norma aceita pela organização. Confira o modelo exato e a interface com base no procedimento aprovado.

## Escolha uma técnica conforme a mídia

- **Disco rígido magnético (HDD).** Se a política aceitar limpeza, use uma sobrescrita aprovada de todos os locais endereçáveis pelo usuário. Para purga, use uma técnica nativa aprovada, com cobertura documentada de áreas fora do alcance das gravações comuns, como setores remapeados. A desmagnetização aprovada é uma opção para HDs compatíveis quando não houver necessidade de reutilização.
- **SSD.** O nivelamento de desgaste, o espaço de reserva e os blocos remapeados limitam o alcance das gravações do computador. Para purga, use uma técnica aprovada que o dispositivo ofereça, como apagamento de blocos ou apagamento criptográfico quando os requisitos forem atendidos. A desmagnetização não funciona em SSDs.
- **Pendrive ou cartão de memória.** Se a política aceitar limpeza, use uma técnica aprovada que cubra todo o espaço endereçável pelo usuário. Verifique se o dispositivo e a conexão específicos oferecem acesso a uma técnica de purga aprovada. Se a purga for exigida e nenhuma técnica aprovada estiver disponível com um resultado verificável, use um processo de destruição aprovado.
- **Disco óptico.** Se nenhuma técnica lógica aprovada oferecer a proteção exigida, como no caso de um CD, DVD ou Blu-ray gravável uma única vez, use um método de destruição aprovado para mídias ópticas.

Use o **apagamento criptográfico** apenas se a criptografia adequada tiver protegido todos os dados-alvo desde o início ou desde a última sanitização efetiva, e se o procedimento sanitizar todas as cópias relevantes das chaves, incluindo cópias de segurança recuperáveis ou em custódia. Confirme a confiabilidade da implementação e quais chaves são cobertas. Consulte a [Rev. 2, seção 3.2](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf).

{{< section-alias "conclusão" >}}

## Verifique, valide e documente

1. **Verifique a execução.** Confira o estado de conclusão, os erros, as anomalias e a condição do dispositivo. Em caso de destruição, inspecione os fragmentos e confirme o equipamento usado.
2. **Valide o resultado.** Decida se a técnica e as evidências atendem à proteção exigida. Se a validação falhar, mantenha o dispositivo sob custódia controlada e use outra técnica aprovada ou um método mais rigoroso.
3. **Registre a destinação.** Anote o identificador do dispositivo, o tipo de mídia, o método, a técnica, o operador, a data, as evidências da verificação, a decisão de validação e a destinação. Consulte a [Rev. 2, seções 4.5–4.6 e apêndice C](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf).

Considere um SSD com dados sensíveis que sairá da sua organização. Se a política exigir purga e o modelo oferecer suporte a um apagamento de blocos aprovado, registre o resultado do comando e valide a cobertura antes da liberação. Se o dispositivo indicar um erro e não restar outra técnica de purga aprovada, mantenha o SSD sob custódia até a destruição aprovada e registre a destinação final.

Se uma ferramenta oferecer um perfil de sobrescrita antigo, verifique a cobertura real e a aprovação antes de escolher um método. Consulte o [histórico dos perfis de sobrescrita DoD 5220.22-M](/articles/dod-5220.22-m-data-sanitization-summarized/).
