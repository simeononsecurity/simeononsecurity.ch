---
title: "Automatizando a conformidade do Windows Server STIG com scripts STIG"
date: 2020-09-09
lastmod: 2026-12-23
description: "Automação STIG histórica para Windows Server 2012 R2, 2016 e 2019 e avaliação das configurações de referência atuais."
---

## Escopo histórico

O [script STIG para servidores Windows independentes](https://github.com/simeononsecurity/Standalone-Windows-Server-STIG-Script) é uma referência histórica para automatizar configurações de segurança em servidores independentes antigos. O README lista estas configurações de referência do sistema operacional:

- Windows Server 2012 R2: STIG V3R2
- Windows Server 2016: STIG V2R2
- Windows Server 2019: STIG V2R2

São revisões históricas, não configurações de referência atuais nem evidências de compatibilidade com Windows Server 2022 ou 2025. Não utilize a automação separada para clientes Windows 10/11 em um servidor.

## Avaliar os requisitos atuais

Os guias técnicos de implementação de segurança (STIG) descrevem requisitos de configuração para produtos e versões específicos. A automação reduz tarefas repetitivas, mas a conclusão de um script não comprova conformidade. Revise as configurações aplicáveis às funções do servidor, ao hardware, aos aplicativos instalados e à política de segurança.

- Consulte o [catálogo STIG do DoD](https://www.cyber.mil/stigs) para os requisitos e revisões atuais aplicáveis.
- Verifique a edição do sistema operacional e a situação das atualizações de segurança de acordo com a [política de ciclo de vida da Microsoft](https://learn.microsoft.com/en-us/lifecycle/).
- Compare as configurações com o [Microsoft Security Compliance Toolkit](https://www.microsoft.com/en-us/download/details.aspx?id=55319). Uma configuração de referência da Microsoft não substitui o STIG aplicável.

## Antes de aplicar alterações de configuração

1. Revise o código-fonte específico do servidor e cada alteração de política. Não execute diretamente um script baixado.
2. Faça backup das políticas e dos dados existentes e prepare um plano de recuperação.
3. Antes da implantação em produção, teste em um ambiente isolado equivalente ao servidor de destino.
4. Após a implantação aprovada, verifique o funcionamento dos serviços e cada verificação STIG. Documente exceções e verificações manuais separadamente.

O script histórico não é um guia de instalação verificado para versões modernas do Windows Server e não garante conformidade.
