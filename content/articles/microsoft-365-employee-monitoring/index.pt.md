---
title: "O que seu empregador vê no Microsoft 365: Teams, arquivos e Copilot"
date: 2026-12-03
lastmod: 2026-12-03
toc: true
draft: false
description: "Saiba quem vê a presença no Teams, arquivos de trabalho, chats excluídos e prompts do Copilot no Microsoft 365, e o que muda em um dispositivo gerenciado."
genre: ["Privacidade", "Cibersegurança"]
tags: ["Microsoft 365", "monitoramento de funcionários", "Microsoft Teams", "Microsoft Purview", "Viva Insights", "Microsoft Copilot"]
cover: "/img/cover/microsoft-365-employee-monitoring.webp"
coverAlt: "Ilustração editorial de um notebook com painéis separados de atividades, reuniões e documentos"
coverCaption: ""
---

Seu empregador tem várias formas de ver **atividades e conteúdo da sua conta corporativa do Microsoft 365**. O organizador de uma reunião do Teams pode ver quando você entrou. Alguém com uma função de relatórios atribuída pode ver a quantidade de mensagens, e um investigador de conformidade com as permissões necessárias pode recuperar mensagens preservadas por uma política de retenção. Cada visualização tem uma finalidade diferente e depende de **quem tem acesso, quais configurações se aplicam e quais dados ainda existem**. [Relatórios de uso do Microsoft 365](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports) · [Política de presença do Teams](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report) · [Microsoft Purview eDiscovery](https://learn.microsoft.com/en-us/purview/edisc)

## Quem vê o quê no Microsoft 365?

Comece pela **função da pessoa e pela pergunta que ela quer responder**. Um gerente que organizou uma reunião tem acesso pela função de organizador. Esse mesmo gerente precisa de permissões separadas para ver relatórios de uso com nomes ou pesquisar conteúdo retido.

| Recurso do Microsoft 365 | Quem costuma ter acesso | O que o recurso mostra |
|---|---|---|
| **Adoption Score** (pontuação de adoção) | Funções elegíveis de administrador e leitor | Adoção em toda a organização e agregações opcionais por grupo |
| **Relatórios de uso** | Funções de relatórios atribuídas e funções elegíveis de administrador | Contagens de atividades e datas da última atividade, com nomes ocultos por padrão |
| **Presença no Teams** | Organizador da reunião e coorganizadores elegíveis | Presença e horários quando a política permite |
| **Viva Insights** | Gerentes e líderes com o recurso habilitado | Padrões agregados de colaboração, sujeitos a limites de privacidade |
| **Purview Audit** | Usuários autorizados de auditoria | Registros de eventos compatíveis |
| **Purview eDiscovery** | Investigadores autorizados | Conteúdo pesquisável dentro do escopo da investigação |

*Em um incidente específico, pergunte qual recurso gerou o registro antes de tirar conclusões com base em uma contagem, horário ou resultado de pesquisa.*

## Como entender as atividades e a presença no Teams

### Adoption Score e relatórios de uso com nomes

**Adoption Score** resume como uma organização usa o Microsoft 365. A Microsoft também oferece relatórios opcionais por grupo, como departamento ou região. O **relatório Teams User Activity** é um relatório de uso separado, com contagens por usuário de mensagens de chats privados, publicações e respostas em canais, chamadas e reuniões. [Visão geral do Adoption Score](https://learn.microsoft.com/en-us/microsoft-365/admin/adoption/adoption-score) · [Controles de privacidade do Adoption Score](https://learn.microsoft.com/en-us/microsoft-365/admin/adoption/privacy) · [Relatório Teams User Activity](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/microsoft-teams-user-activity-preview)

Por padrão, a Microsoft oculta **identificadores de usuários, grupos e sites** nos relatórios de uso. Um administrador global pode alterar essa configuração. A função **Usage Summary Reports Reader** continua recebendo resumos sem detalhes de usuários. Segundo a Microsoft, os relatórios costumam ficar disponíveis em 24 a 72 horas. [Funções e configurações de privacidade dos relatórios de uso](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports)

Preste atenção à **duração de áudio** no relatório do Teams. A Microsoft define esse campo como o tempo de participação em chamadas ou reuniões nas quais o usuário enviou ou recebeu áudio. Um registro de 45 minutos diz pouco sobre quanto tempo alguém falou. [Definições das métricas do Teams](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/microsoft-teams-user-activity-preview)

### Presença em reuniões e qualidade das chamadas

**Relatórios de presença** se referem a reuniões individuais. Um administrador do Teams define se eles ficam desativados, sempre ativados ou a critério do organizador. Quando um relatório está disponível, o organizador e os coorganizadores elegíveis têm acesso. [Política de presença em reuniões](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report) · [Acesso de organizadores e coorganizadores](https://support.microsoft.com/en-us/teams/meetings/manage-meeting-attendance-reports-in-microsoft-teams)

Duas configurações de política distintas controlam **a inclusão de participantes** e **os detalhes dos participantes**. Com **Identify me in attendance reports**, cada participante escolhe se aparece quando a política permite essa escolha. A configuração de detalhes determina se o relatório inclui horários de entrada e saída e duração, ou somente quem participou. [Opções da política de presença](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report)

Quando uma chamada fica picotada, as equipes de suporte usam o **Call Quality Dashboard** para investigar tendências gerais de qualidade e o **Call Analytics** para diagnosticar chamadas ou reuniões específicas. O acesso depende da função no Teams. Essas ferramentas ajudam a investigar uma conexão ruim. O relatório de presença responde quem entrou na reunião. [Configuração e funções do Call Quality Dashboard](https://learn.microsoft.com/en-us/microsoftteams/turning-on-and-using-call-quality-dashboard) · [Teams Call Analytics](https://learn.microsoft.com/en-us/microsoftteams/use-call-analytics-to-troubleshoot-poor-call-quality)

**Exemplo:** em uma reunião de projeto fictícia, um relatório mostra que um participante entrou às 10h04 e saiu às 10h26. A linha registra **22 minutos de conexão** para a sessão exibida. Para confirmar quem aceitou o trabalho de acompanhamento, consulte as anotações da reunião ou o registro de tarefas. O relatório de presença responde a outra pergunta.

### O que o Viva Insights mostra a um gerente

**Viva Insights** mostra a gerentes e líderes habilitados padrões agregados de colaboração, como o tempo gasto em reuniões. A Microsoft distingue o **tamanho mínimo da equipe**, que ajuda a definir se o gerente é elegível, do **tamanho mínimo do grupo**, que oculta resultados de grupos abaixo do limite em determinadas visualizações. A Microsoft documenta cinco como mínimo para essas configurações e permite limites maiores. O acesso dos gerentes também depende da configuração. [Configurações de gerente do Viva Insights](https://learn.microsoft.com/en-us/viva/insights/advanced/setup-maint/manager-settings) · [Proteções de privacidade do Viva Insights](https://learn.microsoft.com/en-us/viva/insights/advanced/privacy/privacy)

**Exemplo:** se a organização define o tamanho mínimo do grupo como oito e apenas seis pessoas do grupo ficam ativas no Outlook e no Teams durante uma semana, o Viva oculta a informação organizacional nas visualizações que aplicam esse limite. Um agregado de um grupo ativo maior pode ajudar a conversar sobre reuniões recorrentes. Avalie as contribuições individuais com base em **resultados do trabalho e conversas com a equipe**.

## O que acontece com arquivos e mensagens excluídas?

### Registros de auditoria e conteúdo pesquisável

**Microsoft Purview Audit** registra ações compatíveis. Por exemplo, um investigador com permissões de auditoria pode pesquisar um download do SharePoint e verificar a operação registrada, o usuário, o horário e o item. **eDiscovery** pesquisa mensagens ou documentos em locais compatíveis. O acesso depende das permissões atribuídas e do escopo do caso. [Atividades de auditoria](https://learn.microsoft.com/en-us/purview/audit-log-activities#file-and-page-activities) · [Propriedades de registros de auditoria](https://learn.microsoft.com/en-us/purview/audit-log-detailed-properties) · [Permissões do eDiscovery](https://learn.microsoft.com/en-us/purview/edisc-permissions)

O padrão do **Audit (Standard)** é 180 dias. Com o **Audit (Premium)**, os registros de auditoria de Exchange Online, SharePoint, OneDrive e Microsoft Entra de usuários elegíveis têm retenção padrão de um ano. Outras atividades costumam ter retenção padrão de 180 dias. Políticas personalizadas de retenção de auditoria prevalecem quando aplicáveis. [Políticas de retenção de auditoria do Purview](https://learn.microsoft.com/en-us/purview/audit-log-retention-policies)

Esses períodos se aplicam aos **registros de eventos**. O documento ou chat original tem regras próprias de retenção.

{{< figure src="purview-audit-retention-comparison.webp" alt="Gráfico de barras que compara os 180 dias padrão do Audit Standard com o ano padrão do Premium para cargas de trabalho elegíveis" caption="A carga de trabalho, a licença do usuário e as políticas personalizadas determinam o período de retenção de auditoria aplicável" >}}

### Versões do SharePoint e o OneDrive de um ex-funcionário

O **histórico de versões** guarda versões anteriores de um arquivo dentro dos limites do SharePoint e do OneDrive. Ele ajuda a responder: “O que o arquivo dizia antes dessa alteração?”. O **log de auditoria** ajuda a responder: “Qual conta executou uma ação compatível nesse arquivo?”. O acesso ao arquivo depende das permissões de compartilhamento e dos procedimentos administrativos. [Limites do histórico de versões do SharePoint e do OneDrive](https://learn.microsoft.com/en-us/sharepoint/document-library-version-history-limits)

Quando um funcionário sai, a **delegação do OneDrive** pode dar acesso ao gerente após a exclusão da conta. A Microsoft documenta que, quando configurada, a delegação automática ao gerente listado é o padrão, com opção para um segundo proprietário. O período padrão de retenção do OneDrive após a exclusão da conta é de 30 dias e pode ser configurado. [Retenção e exclusão do OneDrive](https://learn.microsoft.com/en-us/sharepoint/retention-and-deletion)

### Chats excluídos do Teams

Excluir uma mensagem remove a cópia visível do Teams. Uma **política de retenção ou retenção de eDiscovery** pode preservar uma cópia de conformidade que investigadores autorizados ainda conseguem encontrar. O tempo de preservação depende da política ou retenção aplicável. Um arquivo compartilhado no Teams tem um ciclo de vida próprio no SharePoint ou no OneDrive. [Retenção para o Teams](https://learn.microsoft.com/en-us/purview/retention-policies-teams) · [Como localizar conteúdo do Teams no eDiscovery](https://learn.microsoft.com/en-us/purview/edisc-search-teams)

{{< figure src="teams-message-deletion-and-hold.webp" alt="Diagrama que mostra uma mensagem excluída do Teams saindo da conversa enquanto uma retenção preserva uma cópia de conformidade pesquisável" >}}

## Quem vê os prompts do Microsoft 365 Copilot?

**Microsoft 365 Copilot** respeita o acesso do usuário conectado ao conteúdo da organização. Por exemplo, se um rascunho de política no SharePoint já foi compartilhado com toda a organização, o Copilot pode mostrá-lo a alguém que tenha acesso. Ao investigar um resultado inesperado, confira **quem tem permissão para abrir o arquivo**. [Privacidade de dados e permissões de acesso do Microsoft Copilot](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy)

Os **registros de interação do Copilot** seguem regras separadas. Os registros de auditoria descrevem atividades e recursos acessados. A Microsoft informa que o texto dos prompts e das respostas fica armazenado em uma pasta oculta na caixa de correio Exchange do usuário. Investigadores autorizados pesquisam conteúdo elegível pelo eDiscovery. As **políticas de retenção** definem a preservação e exclusão das interações abrangidas. [Arquitetura de auditoria do Copilot](https://learn.microsoft.com/en-us/copilot/plan/architecture-data-protection-auditing) · [Dados do Copilot no eDiscovery](https://learn.microsoft.com/en-us/purview/edisc-search-copilot-data) · [Políticas de retenção do Copilot](https://learn.microsoft.com/en-us/purview/retention-policies-copilot)

## Um notebook pessoal muda o que seu empregador vê?

Um dispositivo pessoal também gera **atividade na conta corporativa** quando você entra e usa Teams, OneDrive ou outros serviços de trabalho. Os logs de entrada do Microsoft Entra registram a autenticação, incluindo usuário, aplicativo e status da entrada. [Logs de entrada do Microsoft Entra](https://learn.microsoft.com/en-us/entra/identity/monitoring-health/concept-sign-ins)

A **inscrição no Intune** expõe identificadores do dispositivo, como modelo e número de série, a funcionários autorizados. A Microsoft informa que o histórico de navegação pessoal não faz parte dos dados expostos pela inscrição. Isso descreve apenas a visibilidade da inscrição. Para saber mais sobre políticas de trabalho para dispositivos pessoais, consulte o [guia de políticas de uso do próprio dispositivo](/articles/the-challenges-and-opportunities-of-implementing-a-byod-policy/). [Visibilidade da inscrição no Intune](https://learn.microsoft.com/en-us/intune/intune-service/user-help/what-info-can-your-company-see-when-you-enroll-your-device-in-intune)

Em um dispositivo coberto pelo **Microsoft Defender for Endpoint**, analistas de segurança com as permissões necessárias podem ver eventos de conexão de rede. A tabela documentada `DeviceNetworkEvents` inclui um campo de URL ou domínio remoto. Uma conexão registrada pode vir de um aplicativo ou processo em segundo plano. Verifique o processo que iniciou a conexão antes de interpretá-la como atividade de navegação de uma pessoa. [Campos de eventos de rede do Defender](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-devicenetworkevents-table) · [Acesso ao Defender Advanced Hunting](https://learn.microsoft.com/en-us/defender-xdr/advanced-hunting-overview)

{{< youtube id="JAN-NApZlCA" title="O Microsoft Teams está observando você | Veja o que aparece" enable="true" >}}

## O que perguntar à TI ou ao RH

1. **Encontre o aviso de privacidade do trabalho.** Pergunte quais serviços do Microsoft 365 e ferramentas de dispositivo coletam dados, por que a organização os usa e quem vê registros identificados por nome.
2. **Pergunte sobre a ação específica.** Para uma reunião do Teams, confira a política de presença e o acesso do organizador. Para um chat excluído ou interação do Copilot, pergunte sobre retenção e preservação.
3. **Confira a inscrição do dispositivo separadamente.** Se estiver inscrito no Intune, abra **Company Portal → Device Details** para ver como a organização classifica o dispositivo. Pergunte à TI quais ferramentas de segurança ou perfis de trabalho também se aplicam.
4. **Se você é gerente, comece pela decisão.** Use a visualização menos detalhada que resolva o problema. Por exemplo, confira se reuniões recorrentes ocupam mais tempo da equipe do que o esperado antes de solicitar registros de presença com nomes.

Em locais de trabalho do Reino Unido, o **Information Commissioner’s Office** aborda base legal, transparência, necessidade e proporcionalidade em sua orientação sobre monitoramento de trabalhadores. A Microsoft também oferece **orientação de avaliação de impacto à proteção de dados** para organizações que avaliam como implantar e usar o Office 365. Comece pelas regras e avisos do seu local de trabalho. [Orientação do ICO sobre monitoramento de trabalhadores](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/monitoring-workers/data-protection-and-monitoring-workers/) · [Orientação da Microsoft para controladores de dados do Office 365](https://learn.microsoft.com/en-us/compliance/regulatory/gdpr-dpia-office365)

**Peça o nome do relatório ou da política** quando alguém disser que o Microsoft 365 rastreia uma atividade. A resposta indica quais funções têm acesso, o que o registro mede e se a organização ainda mantém o conteúdo original.

## Referências

- [Relatórios do Microsoft 365 e configurações de privacidade dos identificadores](https://learn.microsoft.com/en-us/microsoft-365/admin/activity-reports/activity-reports)
- [Política de presença e participação do Microsoft Teams](https://learn.microsoft.com/en-us/microsoftteams/teams-analytics-and-reports/meeting-attendance-report)
- [Proteções de privacidade do Microsoft Viva Insights](https://learn.microsoft.com/en-us/viva/insights/advanced/privacy/privacy)
- [Microsoft Purview Audit](https://learn.microsoft.com/en-us/purview/audit-solutions-overview) e [Microsoft Purview eDiscovery](https://learn.microsoft.com/en-us/purview/edisc)
- [Dados, privacidade e segurança do Microsoft Copilot](https://learn.microsoft.com/en-us/copilot/microsoft-365/microsoft-365-copilot-privacy)
- [Proteção de dados e monitoramento de trabalhadores, Information Commissioner’s Office do Reino Unido](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/employment/monitoring-workers/data-protection-and-monitoring-workers/)
- [O Microsoft Teams está observando você | Veja o que aparece, The Future Workplace](https://www.youtube.com/watch?v=JAN-NApZlCA)
