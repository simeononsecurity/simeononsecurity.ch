---
title: "Group Policy Objects (GPOs): um guia para o controle do Windows"
date: 2023-06-11
toc: true
draft: false
description: "O que é um GPO do Windows, como ele alcança usuários e computadores e como conferir o resultado com GPResult."
genre:
- Gestão de Rede
- Objetos de Política de Grupo
- GPOs
- Administração do Windows
- Infraestrutura de TI
- Segurança de Rede
- Active Directory
- Gestão de Configuração
- Gestão de Política de Grupo
- Otimização de Rede
tags:
- GPOs
- Objetos de Política de Grupo
- Gestão de Rede
- Administração do Windows
- Active Directory
- Gestão de Configuração
- Segurança de Rede
- Gestão de Política de Grupo
- Otimização de Rede
- Infraestrutura de TI
- Gestão Eficaz de Rede
- Otimização de Configurações de Rede
- Políticas de Segurança Aprimoradas
- Operações Simplificadas
- Melhores Práticas de Política de Grupo
- Solução de Problemas com GPOs
- Hierarquia e Herança de GPOs
- Console de Gestão de Política de Grupo
- Ferramentas de Gestão de Rede
- Dicas para Solução de Problemas com GPOs
cover: /img/cover/A_symbolic_art-style_image_illustrating_a_network_of_interc.webp
coverAlt: Uma imagem em estilo artístico simbólico ilustrando uma rede de engrenagens interconectadas, simbolizando a gestão e otimização eficiente da rede.
coverCaption: 'Desbloqueie o Poder dos GPOs: simplifique a Gestão da Sua Rede Hoje!'
lastmod: 2026-12-29
---
## GPO 101: Tudo o Que Você Precisa Saber Sobre Objetos de Política de Grupo

**Um objeto de Política de Grupo (GPO)** é um conjunto de configurações de política do Windows que você gerencia de forma centralizada nos **Serviços de Domínio Active Directory (AD DS)**. Como aplicar uma configuração da área de trabalho a um usuário e uma configuração de firewall a um computador? Vincule cada GPO ao local da conta de destino. O exemplo piloto mostra como verificar os dois resultados com `gpresult`.

{{< youtube id="rEhTzP-ScBo" >}}

### O que são GPOs e Como Funcionam?

Um GPO de domínio tem duas seções. **Configuração do Computador** gerencia configurações do dispositivo, como regras de firewall, e costuma ser processada na inicialização. **Configuração do Usuário** gerencia configurações do usuário conectado, como o comportamento da área de trabalho, e costuma ser processada no login. O Windows também atualiza em segundo plano as políticas aplicáveis. No processamento padrão, a conta do computador e a conta do usuário têm escopos próprios, definidos pela localização de cada uma no Active Directory.

#### Exemplo prático: aplicar políticas a um usuário e a um computador

Em um domínio de teste, coloque a conta de usuário `ana` em `OU=PilotUsers` e a conta do computador `PC-01`, ingressado no domínio, em `OU=PilotComputers`. Deixe o processamento de loopback desativado e confirme se os dois vínculos estão habilitados e se as contas de destino passam pelos filtros.

1. No **Console de Gerenciamento de Política de Grupo (GPMC)**, vincule `Pilot-User` a `OU=PilotUsers`. Em **Configuração do Usuário**, habilite a configuração que remove o comando Executar do menu Iniciar.
2. Vincule `Pilot-Computer` a `OU=PilotComputers`. Em **Configuração do Computador**, habilite o Firewall do Windows para o perfil de domínio.
3. Reinicie `PC-01` e entre como `ana`. Execute `gpresult /scope user /r` na sessão de Ana. Em um prompt com privilégios elevados em `PC-01`, execute `gpresult /scope computer /r`. Procure `Pilot-User` nos resultados do usuário e `Pilot-Computer` nos resultados do computador.

Se um usuário de fora de `PilotUsers` entrar em `PC-01`, o GPO do computador continuará sendo aplicado. Se Ana entrar em um computador elegível do domínio fora de `PilotComputers`, ela continuará recebendo o GPO de usuário. Em dispositivos compartilhados, como quiosques, o [processamento de loopback](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-processing#loopback-processing-mode) é uma exceção. No modo de mesclagem, o Windows também usa a lista de GPOs do computador para determinar as configurações de usuário. No modo de substituição, usa essa lista no lugar da lista do usuário.

Os GPOs oferecem ampla configurabilidade, permitindo que os administradores definam configurações em várias áreas, tais como:

1. **Políticas de segurança**. Use GPOs para configurar o Firewall do Windows, a atribuição de direitos de usuário e as opções de segurança.

2. **Instalação e Configuração de Software**: Os GPOs facilitam a instalação e configuração automatizadas de pacotes de software nos computadores-alvo. Os administradores podem definir GPOs que especificam quais aplicativos de software devem ser implantados e instalados automaticamente nos computadores dentro do domínio. Essa capacidade simplifica as tarefas de gerenciamento de software e garante configurações consistentes em toda a rede.

3. **Configurações de Área de Trabalho**: Os GPOs permitem que os administradores definam e apliquem configurações de área de trabalho nos computadores em rede. Essas configurações podem incluir papel de parede, configurações de protetor de tela, preferências da barra de tarefas e outros aspectos visuais ou funcionais do ambiente de trabalho. Usando GPOs para configurações de área de trabalho, as organizações podem manter uma experiência de usuário padronizada em seus computadores em rede.

4. **Scripts de Login**: Os GPOs podem ser usados para executar scripts de login, que são conjuntos de instruções que rodam quando um usuário faz login em seu computador. Scripts de login podem realizar várias ações, como mapear unidades de rede, conectar-se a recursos de rede, executar comandos ou configurar configurações específicas do usuário. Isso permite que os administradores automatizem tarefas e configurações específicas do usuário durante o processo de login.

A versatilidade e o poder dos GPOs os tornam uma ferramenta vital para uma gestão eficiente da rede, aplicação consistente de políticas e administração simplificada. Para explorar mais sobre GPOs e aprender a usá-los efetivamente, você pode consultar a [documentação oficial da Microsoft sobre Política de Grupo](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-overview).

### Benefícios do Uso de GPOs

**Objetos de Política de Grupo (GPOs)** oferecem inúmeras vantagens quando se trata de gerenciar e configurar configurações dentro da sua rede. Veja alguns dos principais benefícios:

1. **Gestão e Configuração Centralizadas**: Os GPOs permitem que você gerencie e configure centralmente as configurações para grupos de computadores ou usuários na sua rede. Essa abordagem centralizada simplifica a administração e economiza tempo e esforço, especialmente em redes maiores. Em vez de configurar manualmente as configurações em cada computador ou conta de usuário, você pode definir políticas uma vez e elas serão aplicadas automaticamente aos alvos relevantes.

2. **Aplicação Consistente de Políticas**: Com os GPOs, você pode aplicar políticas e configurações de forma consistente em toda a sua rede. Ao definir políticas no nível do domínio ou da unidade organizacional (OU), você garante que todos os computadores e usuários sigam as configurações especificadas. Essa consistência aumenta a segurança e reduz o risco de vulnerabilidades ou configurações incorretas que podem levar a falhas de segurança ou problemas operacionais.

3. **Automação de Tarefas de Gerenciamento de Rede**: Os GPOs permitem a automação de várias tarefas de gerenciamento de rede, simplificando as operações e garantindo consistência. Por exemplo, você pode usar os GPOs para automatizar a **instalação e configuração de software**, permitindo implantar pacotes de software nos computadores-alvo sem intervenção manual. Além disso, você pode aplicar **configurações de área de trabalho** como papel de parede, protetor de tela e opções de segurança em toda a rede. Os GPOs também possibilitam a execução de **scripts de logon** que realizam ações específicas quando os usuários fazem login, como mapear unidades de rede ou executar comandos personalizados.

Ao usar o poder dos GPOs, você pode alcançar um gerenciamento eficiente, aplicação consistente de políticas e automação simplificada das tarefas de gerenciamento de rede. Isso, em última análise, leva a maior produtividade, segurança e estabilidade dentro do seu ambiente de rede.

Para saber mais sobre os GPOs e suas capacidades, você pode consultar a [documentação oficial da Microsoft sobre Política de Grupo](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-overview).


### Hierarquia e Herança dos GPOs

O Windows processa a Política de Grupo nesta ordem padrão. **Política local → site → domínio → OU pai → OU filha**. Uma **unidade organizacional (OU)** é um contêiner no Active Directory que armazena objetos, como contas de usuários e computadores. O GPO fica armazenado no domínio. Os vínculos determinam onde o Windows considera o GPO para aplicação.

Por exemplo, se você vincular um GPO à OU `Marketing`, as contas elegíveis na OU filha `Design` normalmente herdam esse GPO. Se um GPO vinculado a `Design` definir a mesma configuração, o GPO da OU filha normalmente tem precedência. Um **vínculo imposto** ou o **bloqueio da herança** altera essas regras. Filtros de segurança e WMI restringem ainda mais os destinatários do GPO vinculado.

Consulte a [documentação da Microsoft sobre o processamento da Política de Grupo](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-processing) para ver a precedência e as exceções.


### Console de Gerenciamento de Política de Grupo (GPMC)
O **Console de Gerenciamento de Política de Grupo (GPMC)** é uma ferramenta poderosa que facilita o gerenciamento dos **Objetos de Política de Grupo (GPOs)** na sua rede. Ele oferece uma interface gráfica amigável para criar, editar e gerenciar GPOs de forma eficiente.

Com o GPMC, você pode realizar várias tarefas relacionadas ao gerenciamento de GPOs, incluindo:

1. **Visualizar e gerenciar a hierarquia dos GPOs**: O GPMC permite visualizar e navegar pela hierarquia dos GPOs na sua rede. Você pode entender facilmente a relação entre diferentes GPOs e seus vínculos com as **Unidades Organizacionais (OUs)**.
2. **Criar e editar GPOs**: O GPMC oferece opções intuitivas para criar novos GPOs. Por exemplo, você pode clicar com o botão direito em uma OU e selecionar "Criar um GPO neste domínio e vinculá-lo aqui." Isso permite associar facilmente GPOs a OUs específicas. Depois de criado, você pode editar os GPOs selecionando-os no GPMC e clicando no botão "Editar".
3. **Vincular GPOs às OUs**: O GPMC possibilita vincular GPOs a OUs específicas, garantindo que as políticas e configurações definidas nos GPOs sejam aplicadas aos computadores e usuários correspondentes dentro dessas OUs. Esse mecanismo de vínculo ajuda a implementar configurações direcionadas para diferentes grupos na sua rede.
4. **Visualizar status e configurações dos GPOs**: O GPMC fornece informações abrangentes sobre o status e as configurações dos seus GPOs. Você pode verificar facilmente as políticas aplicadas, configurações e detalhes de herança para cada GPO. Essa visibilidade permite validar e solucionar problemas de implantação dos GPOs de forma eficaz.
5. **Delegar tarefas de gerenciamento de GPOs**: O GPMC suporta a delegação de tarefas de gerenciamento de GPOs para outros administradores. Esse recurso permite distribuir responsabilidades e simplificar os processos de gerenciamento de GPOs dentro da sua organização.

Instale o GPMC como um recurso do Windows Server ou por meio das **Ferramentas de Administração de Servidor Remoto (RSAT)** em um cliente Windows compatível. Consulte o [guia da Microsoft para instalar e gerenciar o GPMC](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console).


### Criando e editando GPOs
Criar e editar **Objetos de Política de Grupo (GPOs)** é um processo relativamente simples usando o **Console de Gerenciamento de Política de Grupo (GPMC)**. Para criar um novo GPO, basta clicar com o botão direito na OU onde deseja vincular o GPO e selecionar "Criar um GPO neste domínio e vinculá-lo aqui." Você pode então dar um nome ao GPO e configurar suas definições.
Por exemplo, vincule um GPO de firewall a uma OU de teste que contenha contas de computador. Defina as opções de firewall em **Configuração do Computador** e confirme o resultado em um computador piloto antes de ampliar o escopo do vínculo.

Para editar um GPO, basta selecionar o GPO no GPMC e clicar no botão "Editar". Isso abrirá o **Editor de Política de Grupo**, que permite configurar as configurações no GPO. Dentro do Editor de Política de Grupo, você pode navegar por diferentes categorias de políticas e modificar suas configurações conforme suas necessidades.
Por exemplo, digamos que você tenha um GPO existente que define configurações de área de trabalho para um grupo de usuários. Você pode selecionar o GPO no GPMC, clicar no botão "Editar" e então navegar até a seção "Configuração do Usuário" no Editor de Política de Grupo. A partir daí, você pode modificar várias configurações relacionadas ao ambiente da área de trabalho, como papel de parede, protetor de tela ou redirecionamento de pastas.

Ao criar e editar GPOs, é importante seguir as **melhores práticas** para garantir que seus GPOs sejam eficazes e eficientes. Isso inclui **testar os GPOs** em um ambiente não produtivo antes de implantá-los na sua rede, e **documentar suas configurações de GPO** para referência futura. Seguir essas práticas ajuda a minimizar o risco de consequências indesejadas e garante que seus GPOs estejam alinhados com os requisitos da sua rede.

Para informações mais detalhadas sobre criação e edição de GPOs, você pode consultar a [documentação oficial da Microsoft](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console).

### Configurações e configurações comuns de GPO

Quando se trata de **Objetos de Política de Grupo (GPOs)**, existem muitas configurações e opções que podem ser usadas para gerenciar e controlar sua rede. Aqui estão algumas das configurações e opções mais comuns:

- **Políticas de segurança**. Use GPOs para configurar o Firewall do Windows, a atribuição de direitos de usuário e as opções de segurança.

- **Instalação e configuração de software**: Os GPOs fornecem um mecanismo poderoso para **implantar aplicativos** e **configurar as configurações de aplicativos** em computadores da rede. Você pode usar os GPOs para instalar automaticamente pacotes de software, personalizar configurações de aplicativos e garantir configurações consistentes de software em toda a sua rede. Por exemplo, você pode implantar ferramentas de produtividade como o Microsoft Office ou aplicativos específicos para o seu negócio.

- **Configurações da área de trabalho**: Com os GPOs, você pode definir e impor **configurações da área de trabalho** em computadores da rede. Isso inclui configurar o plano de fundo da área de trabalho, protetor de tela, preferências da barra de tarefas e mais. Ao impor configurações padronizadas da área de trabalho, você garante uma experiência de usuário consistente e mantém a coesão visual em toda a organização.

- **Scripts de logon**: Os GPOs permitem a execução de **scripts de logon** quando os usuários fazem login em seus computadores. Esses scripts podem realizar várias ações, como mapear unidades de rede, conectar-se a recursos, executar comandos ou configurar configurações específicas do usuário. Scripts de logon automatizam tarefas repetitivas e permitem personalizar o ambiente do usuário durante o logon.

- **Configurações do Microsoft Edge**. Use os modelos administrativos do Edge para gerenciar opções como a página inicial e as configurações de proxy. Consulte o [guia da Microsoft para configurar o Edge com a Política de Grupo](https://learn.microsoft.com/en-us/deployedge/configure-microsoft-edge).

- **Configurações do Windows Update**: Os GPOs permitem configurar as **configurações do Windows Update** em computadores da rede. Você pode especificar políticas de atualização automática, agendar instalações de atualizações e controlar o comportamento das atualizações. Isso garante que os computadores da sua rede permaneçam atualizados com os patches de segurança e atualizações de recursos mais recentes.

A Microsoft documenta como o [escopo e a filtragem da Política de Grupo](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-scope) determinam quem recebe essas configurações.

Ao usar o poder dos GPOs e personalizar essas configurações para atender aos objetivos da sua organização, você pode estabelecer um ambiente de rede bem gerenciado e controlado, adaptado às suas necessidades específicas.

### Solução de problemas com GPOs

Comece pelo computador e pelo usuário afetados. Os resultados mostram quais políticas o Windows aplicou à sessão e ao dispositivo.

- **Um GPO não aparece**. Na sessão do usuário afetado, execute `gpresult /scope user /r`. Para a política de computador, execute `gpresult /scope computer /r` em um prompt com privilégios elevados no dispositivo afetado. Se o GPO não aparecer, verifique a OU da conta, o estado do vínculo, a seção correspondente do GPO e os filtros de segurança ou WMI.
- **A configuração incorreta tem precedência**. Use um relatório HTML do GPResult para identificar a configuração efetiva e o GPO que prevaleceu. No GPMC, **Resultados da Política de Grupo** mostra os resultados observados e **Modelagem da Política de Grupo** simula as alterações propostas.
- **Os resultados diferem entre controladores de domínio**. Verifique a replicação do contêiner do GPO no Active Directory e a replicação dos arquivos correspondentes no SYSVOL.

Use o [guia de solução de problemas com o GPResult](/articles/gpresult-troubleshoot-group-policy/) para gerar um relatório HTML e interpretar as políticas ausentes ou negadas. Para comparar os relatórios antes e depois de cada alteração, siga o [laboratório de GPResult em uma única unidade organizacional de teste](/articles/group-policy-not-applying-gpresult/).

Siga o [guia da Microsoft para solucionar problemas de Política de Grupo](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/applying-group-policy-troubleshooting-guidance) para gerar o relatório do GPResult e verificar o log de eventos da Política de Grupo. A [referência do comando `gpresult`](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/gpresult) lista as opções do relatório.

### Melhores práticas para gerenciamento de GPO

Para maximizar a eficácia e eficiência dos seus **Objetos de Política de Grupo (GPOs)**, você precisa seguir as **melhores práticas para gerenciamento de GPO**. Ao aderir a essas práticas, você pode garantir o funcionamento tranquilo das suas **tarefas de gerenciamento de rede**. Aqui estão algumas melhores práticas recomendadas:

- **Teste os GPOs em um ambiente não produtivo**: Antes de implantar os GPOs na sua rede de produção, você deve **testá-los em um ambiente não produtivo**. Isso permite identificar e corrigir quaisquer problemas ou conflitos potenciais antes de impactar sua rede ao vivo.

- **Documente as configurações dos GPOs**: **Documentar as configurações dos seus GPOs** é essencial para referência futura e solução de problemas. Essa documentação deve incluir detalhes como o **propósito do GPO**, suas **configurações** e quaisquer **dependências ou requisitos**.

- **Use nomes descritivos**: Atribua nomes **descritivos e significativos** aos seus GPOs. Nomes claros e intuitivos facilitam a identificação do propósito ou função de cada GPO, especialmente ao gerenciar muitos GPOs na sua rede.

- **Use filtros para restringir o escopo**. O vínculo de um GPO define o escopo inicial. A filtragem de segurança restringe os usuários ou computadores elegíveis conforme as permissões. A filtragem WMI avalia condições no computador de destino.

- **Evite a complexidade excessiva dos GPOs**: Embora os GPOs ofereçam grande flexibilidade, é importante **evitar torná-los excessivamente complexos**. Incluir muitas configurações ou configurações em um único GPO pode dificultar o gerenciamento e a solução de problemas. Em vez disso, considere criar GPOs separados para diferentes propósitos ou configurações, mantendo cada GPO focado em um conjunto específico de configurações.

Ao implementar essas melhores práticas, você pode otimizar o gerenciamento dos seus GPOs, simplificar as tarefas de configuração da rede e garantir a operação consistente e eficiente da sua rede.

Para orientações adicionais sobre melhores práticas de gerenciamento de GPO, você pode consultar a **documentação oficial da Microsoft sobre gerenciamento de Política de Grupo**. Este recurso fornece informações detalhadas e recomendações para ajudá-lo a gerenciar efetivamente os GPOs na sua rede.

## Conclusão

{{< figure src="gpo-hierarchy-inheritance-active-directory.webp" alt="Diagrama mostrando a hierarquia e herança de GPOs dentro de um domínio Active Directory, desde GPOs no nível de domínio até GPOs em unidades organizacionais" >}}

Concluindo, os **Objetos de Política de Grupo (GPOs)** oferecem benefícios significativos no gerenciamento e configuração de definições dentro de uma rede Windows. Usando a hierarquia e herança de GPO, o Console de Gerenciamento de Política de Grupo (GPMC) e aderindo às melhores práticas, você pode gerenciar efetivamente os GPOs e manter a consistência em toda a sua rede.

Os GPOs fornecem controle centralizado sobre aspectos críticos como **políticas de segurança**, **instalações de software** e **configurações de área de trabalho**. Esse nível de controle ajuda a impor configurações padronizadas, aumentar a segurança e simplificar as tarefas de gerenciamento de rede.

Escolha onde vincular o GPO conforme a localização da conta de destino. No processamento padrão, use a OU da conta do computador para as configurações do dispositivo e a OU da conta do usuário para as configurações de usuário. Confira os dois resultados em um computador piloto antes de aplicar os GPOs em maior escala.

O **Console de Gerenciamento de Política de Grupo (GPMC)** é uma ferramenta poderosa que facilita o gerenciamento e a administração dos GPOs. Ele fornece uma interface abrangente para criar, editar e vincular GPOs aos contêineres apropriados na sua rede. Além disso, o GPMC permite realizar tarefas avançadas como backup e restauração, geração de relatórios e delegação de permissões administrativas.

Ao solucionar problemas de GPO, ferramentas como **GPResult** e **Modelagem de Política de Grupo** podem ajudar no diagnóstico e resolução de problemas. O GPResult permite visualizar as configurações de GPO aplicadas a um computador ou usuário específico, enquanto a Modelagem de Política de Grupo permite simular a aplicação dos GPOs para identificar quaisquer conflitos ou discrepâncias.

Seguindo as **melhores práticas para gerenciamento de GPO**, incluindo testar os GPOs em um ambiente não produtivo, documentar configurações, usar nomes descritivos, implementar filtragem de segurança e evitar complexidade excessiva, você pode otimizar a eficácia e eficiência dos seus GPOs.

No geral, os GPOs ajudam os administradores de TI a simplificar as tarefas de gerenciamento de rede, impor configurações consistentes e aumentar a segurança em suas redes Windows. Adotar os GPOs e suas ferramentas e melhores práticas associadas pode melhorar significativamente sua administração de TI e contribuir para um ambiente de rede bem gerenciado.

Para mais informações e orientações detalhadas sobre o gerenciamento de GPOs, você pode consultar a **documentação oficial da Microsoft sobre Política de Grupo**. Este recurso fornece informações abrangentes, exemplos e melhores práticas para auxiliá-lo a usar os GPOs efetivamente na sua rede.

## Referências

- [Visão Geral da Política de Grupo - Documentação Microsoft](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-overview)
- [Console de Gerenciamento de Política de Grupo (GPMC) no Microsoft Learn](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-management-console)
- [Solução de Problemas de Política de Grupo - Documentação Microsoft](https://learn.microsoft.com/en-us/troubleshoot/windows-server/group-policy/applying-group-policy-troubleshooting-guidance)
- [Escopo e filtragem da Política de Grupo no Microsoft Learn](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-scope)
