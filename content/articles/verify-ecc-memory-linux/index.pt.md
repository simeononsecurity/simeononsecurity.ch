---
title: "Como verificar a memória ECC no Linux"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Verifique se o ECC está ativo no Linux. Confira o hardware, o firmware e os contadores de erros de memória."
genre: ["Guias de hardware","Confiabilidade do sistema"]
tags: ["Memória ECC","Linux","EDAC","Erros de memória","Laboratório doméstico"]
cover: "/img/cover/ecc-memory-linux-diagnostics.webp"
coverAlt: "Ilustração de um módulo de memória acima de uma placa-mãe escura com trilhas em ciano"
coverCaption: ""
---

Para verificar se a **memória ECC** está ativa no Linux, confira a combinação de hardware, verifique o modo de memória ativo no firmware e procure registros de erros de memória no host. Um contador legível em zero indica que nenhum erro daquele tipo foi registrado para aquele controlador durante o intervalo de contagem. Sem contadores, a notificação de erros pelo Linux fica sem confirmação.

Faça as verificações no **host físico** do servidor do laboratório doméstico ou do dispositivo de armazenamento conectado à rede (NAS). Uma máquina virtual vê o hardware e os dados de telemetria que o hipervisor disponibiliza. O [guia sobre memória ECC](/articles/the-role-of-ecc-memory-in-mitigating-data-corruption/) explica como a correção de erros protege os dados.

## Verifique o hardware e o firmware

Compare com a documentação do fabricante os modelos exatos de **processador e placa-mãe ou NAS, além dos códigos dos módulos de memória instalados**. Confira o tipo de módulo compatível e quais slots devem ser ocupados. Procure uma confirmação explícita de suporte a ECC no sistema para sua combinação de processador e memória. O ECC integrado de DDR5 atua dentro de cada chip DRAM e não cobre a ligação com o controlador de memória. [Explicação da Kingston sobre ECC integrado aos chips DDR5](https://www.kingston.com/en/blog/pc-performance/ddr5-overview)

No **BIOS ou UEFI**, confira o modo de memória ativo se o fabricante exibir essa informação. Anote a versão do firmware e o valor exato que aparece. Se a placa mostrar apenas `Auto`, consulte a descrição do fabricante para sua configuração. Uma entrada no inventário não esclarece qual modo está ativo.

Use [dmidecode](https://www.nongnu.org/dmidecode/) para ler o **SMBIOS**, o inventário de hardware fornecido pelo firmware. O tipo 16 descreve o conjunto físico de memória. O tipo 17 descreve os dispositivos de memória instalados. Leia o código de cada módulo em um slot ocupado e compare a largura de dados (`Data Width`) com a largura total (`Total Width`) quando ambos os valores estiverem disponíveis.

```sh
sudo dmidecode --type 16
sudo dmidecode --type 17
```

O **tipo de correção de erros (`Error Correction Type`)** do tipo 16 com valor `Multi-bit ECC` indica que, segundo o firmware, o conjunto admite ECC de múltiplos bits. Uma largura total maior que a de dados é outro indício. Confirme o modo configurado com dados do firmware ou do driver antes de concluir. [Especificação SMBIOS, tipos 16 e 17](https://www.dmtf.org/sites/default/files/standards/documents/DSP0134_3.9.0.pdf)

## Consulte os dados de erros de memória no Linux

No Linux, **EDAC** significa detecção e correção de erros. Um driver com suporte ao registro de erros expõe os controladores de memória como `mc0`, `mc1` e assim por diante. Execute esta verificação somente de leitura em um shell POSIX, como `sh`. [Documentação do EDAC no Linux](https://docs.kernel.org/driver-api/edac.html)

```sh
for mc in /sys/devices/system/edac/mc/mc[0-9]*; do
  [ -d "$mc" ] || continue
  for field in mc_name ce_count ue_count seconds_since_reset; do
    [ -r "$mc/$field" ] || continue
    printf '%s/%s ' "${mc##*/}" "$field"
    cat "$mc/$field"
  done
done
```

**`ce_count`** conta os erros corrigíveis. **`ue_count`** conta os erros incorrigíveis. Use **`seconds_since_reset`** para interpretar o intervalo de contagem quando o driver expuser esse campo. Se existir, `dimm_edac_mode` em um diretório `dimm*` ou `rank*` indica o modo informado pelo driver para o módulo ou rank correspondente. [Interface sysfs do EDAC no Linux](https://www.kernel.org/doc/Documentation/ABI/testing/sysfs-devices-edac)

Se o laço não mostrar contagens aproveitáveis, consulte o **log do kernel da inicialização atual**. Em um host com systemd, execute o comando abaixo. Nos demais casos, consulte o log do kernel com `sudo dmesg`. Procure uma mensagem que mencione a memória de forma explícita. Uma mensagem de inicialização do driver ou um erro genérico de hardware não confirma o registro de erros de memória.

```sh
sudo journalctl -k -b --no-pager | grep -Ei 'EDAC|GHES|APEI|hardware error|ECC'
```

Em alguns sistemas, **o firmware recebe o erro primeiro** e repassa um registro do erro ao sistema operacional. Procure uma seção sobre memória dentro do registro. Leia o evento no contexto do log completo e verifique o log de gerenciamento de hardware se o sistema tiver um. A ausência de mensagens não confirma a entrega de eventos. Se o acesso ao log falhar, anote a falha em separado. [Formato dos registros de erros de firmware no Linux](https://docs.kernel.org/firmware-guide/acpi/apei/output_format.html)

## Compare dois hosts de um laboratório doméstico

Estes **exemplos ilustrativos** mostram como interpretar a mesma informação no inventário de firmware com evidências diferentes no Linux.

| Evidência | Host A, contadores no Linux | Host B, sem contadores aproveitáveis |
| --- | --- | --- |
| Hardware | O fabricante dá suporte ao processador, à placa e aos módulos DIMM instalados | O fabricante dá suporte ao processador, à placa e aos módulos DIMM instalados |
| Firmware | O SMBIOS indica `Multi-bit ECC`. O firmware mostra o modo ECC ativo | O SMBIOS indica `Multi-bit ECC`. O modo ativo está indisponível |
| Linux | `mc0/ce_count 0` e `mc0/ue_count 0` | Sem contagens EDAC legíveis nem registros de erros de memória para a inicialização atual |
| Conclusão registrada | ECC ativo segundo o firmware. Contadores do Linux disponíveis com zero erros registrados | Suporte a ECC documentado. Modo ativo e notificação pelo Linux sem confirmação |

*No host A, zero descreve o intervalo observado. No host B, anote as evidências ausentes e consulte o mecanismo de notificação documentado pelo fabricante.*

## Guarde sua lista de verificação

- **Hardware:** Anote os modelos do processador e da placa ou NAS, além dos códigos dos módulos DIMM instalados. Guarde a configuração aceita pelo fabricante.
- **Firmware:** Anote em separado a versão do firmware, o modo de memória ativo quando aparecer e o tipo de correção do SMBIOS.
- **Linux:** Anote a versão do kernel retornada por `uname -r`, o nome do controlador, as contagens CE e UE, o tempo desde a última reinicialização dos contadores, se estiver disponível, e os registros de erros específicos de memória.
- **Decisão:** Registre em separado se o ECC está ativo e se o Linux notifica erros. Guarde uma referência inicial com data. Se os erros corrigidos voltarem a ocorrer, compare leituras dentro do mesmo intervalo de contagem e siga o diagnóstico do fabricante.
