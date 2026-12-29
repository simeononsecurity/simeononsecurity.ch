---
title: "Proteja seus dados com a regra de backup 3-2-1."
date: 2023-03-21
lastmod: 2026-12-29
toc: true
draft: false
description: "Configure backups 3-2-1 de fotos com um notebook, uma unidade USB desconectada e uma cópia externa. Restaure uma versão anterior."
tags: ["estratégia de backup", "Proteção de dados", "cíber segurança", "redundância de dados", "prevenção de perda de dados", "recuperação de dados", "conformidade", "discos rígidos externos", "serviços de armazenamento em nuvem", "armazenamento conectado à rede", "software de backup", "backups automatizados", "segurança de dados", "recuperação de desastres", "backup externo", "backups redundantes", "práticas recomendadas de backup", "soluções de backup", "tipos de armazenamento", "segurança de dados"]
cover: "/img/cover/A_cartoon_character_with_a_cape_holding_a_shield.webp"
coverAlt: "Um personagem de desenho animado com uma capa segurando um escudo com o número 3 nele, em pé sobre duas caixas de armazenamento, uma representando um disco rígido e a outra uma nuvem, e apontando para um globo representando armazenamento externo."
coverCaption: ""
---

**A regra de backup 3-2-1: proteja seus dados hoje**

O que você recuperaria se o notebook falhasse ou a pasta de fotos fosse sobrescrita? Mantenha os arquivos de trabalho e dois backups, um deles em outro local. Restaure um arquivo antigo para testar o plano. O exemplo usa um notebook, uma unidade USB desconectada e um backup externo com versões.

{{< youtube id="HuNetlyglz4" enable="true" title="A regra de backup 3-2-1: proteja seus dados hoje" >}}

[Assista no YouTube](https://www.youtube.com/watch?v=HuNetlyglz4)

______

## Compreendendo a regra de backup 3-2-1

A regra 3-2-1 distribui as cópias entre tipos de armazenamento e locais diferentes:

- **3** cópias de seus dados são criadas
- **2** diferentes tipos de armazenamento são usados
- **1** cópia é armazenada externamente

Em essência, você tem três cópias de seus dados: a cópia original e dois backups. Essas cópias são armazenadas em dois tipos diferentes de armazenamento, como um disco rígido externo e um serviço de armazenamento em nuvem. Além disso, uma das cópias de backup é armazenada externamente, fornecendo uma camada adicional de proteção contra desastres físicos, como incêndios ou inundações.

A cópia de trabalho e o backup local muitas vezes ficam no mesmo local. As [orientações de backup da CISA](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-165a) recomendam backups offline e testes regulares de restauração.

______


### Por que você deve usar a regra de backup 3-2-1

Existem várias razões pelas quais você deve considerar o uso da regra de backup 3-2-1 para proteger seus dados:

- **Proteção contra perda de dados**: a perda de dados pode ocorrer por vários motivos, incluindo falha de hardware, ataques cibernéticos e desastres naturais. Ao ter três cópias de seus dados armazenados em vários locais, você pode reduzir o risco de perder todos os seus dados de uma só vez.
- **Redundância**: a regra de backup 3-2-1 fornece redundância ao ter várias cópias de seus dados armazenados em diferentes locais e tipos de armazenamento. Se uma cópia falhar ou for corrompida, você ainda pode contar com as outras cópias para recuperar seus dados.
- **Recuperação rápida e fácil**: Ter várias cópias de seus dados também facilita a recuperação em caso de perda de dados. Você pode restaurar rapidamente seus dados de um backup sem ter que passar pelo processo demorado de recriar arquivos perdidos.
- **Econômico**: Embora possa parecer caro criar três cópias de seus dados, a regra de backup 3-2-1 pode ser econômica a longo prazo. Ao evitar a perda de dados e reduzir a necessidade de serviços caros de recuperação de dados, você pode economizar dinheiro a longo prazo.
- **Conformidade**: certos setores podem exigir que as empresas tenham uma estratégia de backup para cumprir os regulamentos. A regra de backup 3-2-1 é um padrão amplamente aceito que pode ajudá-lo a atender a esses requisitos.

______


## Implementando a regra de backup 3-2-1

Agora que você entende os benefícios da regra de backup 3-2-1, é hora de implementá-la. Aqui estão algumas dicas para ajudar você a começar:

- **Escolha seus tipos de armazenamento**: para implementar a regra de backup 3-2-1, você precisa escolher dois tipos de armazenamento diferentes. Algumas opções populares incluem discos rígidos externos, serviços de armazenamento em nuvem e dispositivos de armazenamento conectado à rede (NAS). Considere a quantidade de dados que você precisa para fazer backup e escolha os tipos de armazenamento que podem atender às suas necessidades.

- **Automatize seus backups**: a criação manual de backups pode ser demorada e sujeita a erros. Em vez disso, considere automatizar seus backups usando um software de backup. Muitas opções de software de backup estão disponíveis, gratuitas e pagas. Algumas opções populares incluem [Acronis](https://www.acronis.com/), [Backblaze](https://www.backblaze.com/), e [Carbonite](https://www.carbonite.com/).

- **Teste seus backups**: Criar backups é apenas o primeiro passo. É essencial testar regularmente seus backups para garantir que seus dados sejam recuperáveis em caso de perda de dados. Certifique-se de ter um plano para testar seus backups, seja um processo manual ou automatizado.

- **Armazene seus backups fora do local**: Armazenar pelo menos uma cópia do seu backup fora do local é um componente essencial da regra de backup 3-2-1. Considere usar um serviço de armazenamento em nuvem ou armazenar um backup físico em um local separado de seus backups principais.

- **Criptografe seus backups**: é importante garantir que seus backups estejam protegidos contra olhares indiscretos. Considere o uso de criptografia para proteger seus backups contra acesso não autorizado. Muitas opções de software de backup incluem recursos de criptografia, mas certifique-se de pesquisar e entender o método de criptografia que está sendo usado.

- **Atualize seus backups regularmente**: é essencial atualizar seus backups regularmente para garantir que você tenha a versão mais atualizada de seus dados. Considere o uso de backups incrementais, que fazem backup apenas das alterações feitas desde o último backup, para reduzir o tempo de backup e o espaço de armazenamento.

______

## Monte um plano de backup para as fotos da família

Escolha uma foto sem informações sensíveis. Salve uma cópia de teste como `restore-check.jpg` e anote suas dimensões originais. Mantenha as fotos reais fora da pasta de teste.

| Cópia | Local | Exemplo de frequência |
| --- | --- | --- |
| Cópia de trabalho | Pasta de fotos no notebook | Importe novas fotos como de costume. |
| Backup local | Unidade USB externa | Faça backup com versões a cada importação ou toda semana. Ejete e desconecte a unidade depois. |
| Backup fora do local | Serviço de backup com versões e acesso protegido à conta | Faça backup diariamente. Defina uma retenção suficiente para recuperar um arquivo sobrescrito percebido mais tarde. |

A sincronização pode propagar alterações e exclusões. Confirme se o serviço guarda versões antigas e oferece restauração. Guarde os dados de recuperação da conta e a chave de criptografia do backup em um local protegido e separado do notebook.

### Restaure uma versão mais antiga

1. Faça backup da pasta de teste nos dois destinos. Confira as datas e confirme que o arquivo de teste aparece em cada cópia.
2. Recorte somente a foto de teste. Faça outro backup e confirme que as duas versões aparecem.
3. Restaure a versão externa mais antiga em uma nova pasta chamada `restore-test`. Se o serviço baixar para a pasta padrão, mova a cópia baixada. Deixe a foto de trabalho onde está.
4. Abra a cópia restaurada e compare as dimensões com seu registro. Reconecte a unidade USB e restaure sua versão mais antiga em uma pasta separada. Compare também as dimensões da cópia USB com seu registro. Registre a data da versão e o tempo de restauração de cada cópia. Se faltar o original, revise a retenção e repita o teste.

Para um serviço ou máquina virtual, consulte o [exercício de restauração no laboratório doméstico](/articles/homelab-backup-restore-drill/). Ele verifica se o aplicativo restaurado funciona.

## Conclusão

Concluindo, a regra de backup 3-2-1 é uma estratégia de backup essencial que garante que seus dados sejam armazenados com segurança em vários locais e tipos de armazenamento. Com a crescente ameaça de perda de dados devido a ataques cibernéticos, desastres naturais e falhas de hardware, é crucial ter um plano de backup em vigor. Ao implementar a regra de backup 3-2-1, você pode proteger seus dados valiosos, reduzir o risco de perda de dados e recuperar-se rapidamente da perda de dados. Reserve um tempo para escolher seus tipos de armazenamento, automatizar seus backups, testar seus backups regularmente, armazenar seus backups externamente, criptografar seus backups e atualizá-los regularmente. Ao seguir estas etapas, você pode ter certeza de que seus dados estão seguros e facilmente recuperáveis em caso de desastre.
