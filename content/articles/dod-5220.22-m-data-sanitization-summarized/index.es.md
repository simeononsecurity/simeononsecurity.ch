---
title: "Sobrescritura DoD 5220.22-M y saneamiento actual de soportes"
date: 2023-02-12
lastmod: 2026-12-31
toc: true
draft: false
description: "Qué significaba la sobrescritura DoD 5220.22-M y cómo elegir y verificar un método actual de saneamiento de soportes."
tags: ["DoD 5220.22-M", "Saneamiento de soportes", "NISPOM", "NIST SP 800-88", "Sobrescritura de datos", "Seguridad de los datos"]
cover: "/img/cover/An_image_of_a_hard_drive_being_securely_erased_using_data.webp"
coverAlt: "Un disco duro con un símbolo de borrado seguro de datos"
coverCaption: ""
---

Tu herramienta de borrado de discos ofrece un perfil **DoD 5220.22-M**. ¿Conviene usarlo para dar salida a una unidad retirada? La etiqueta identifica un perfil histórico de sobrescritura. Elige la técnica según el dispositivo, la sensibilidad de los datos, el destino de la unidad y las normas aplicables al soporte. [NIST SP 800-88 Rev. 2](https://csrc.nist.gov/pubs/sp/800/88/r2/final) establece el marco actual de saneamiento de soportes.

{{< section-alias "qué-es-la-especificación-dod-522022-m" "por-qué-es-importante-la-especificación-dod-522022-m" >}}

## Qué significaba la etiqueta histórica

DoD 5220.22-M era el **Manual Operativo del Programa Nacional de Seguridad Industrial (NISPOM)** de Estados Unidos. Una antigua matriz de borrado y saneamiento especificaba una secuencia de sobrescritura para los discos magnéticos a los que se aplicaba. La secuencia escribía un carácter, su complemento y un carácter aleatorio, y después verificaba el resultado. La matriz prohibía este método para sanear soportes con información clasificada como Alto Secreto. Consulta [la matriz histórica del NISPOM, método d](https://allegrosupport.com/products/d522022m.pdf).

El Departamento de Defensa de Estados Unidos retiró del manual las especificaciones de sobrescritura en 2006. La actual [norma NISPOM, 32 CFR parte 117](https://www.ecfr.gov/current/title-32/subtitle-A/chapter-I/subchapter-D/part-117) regula la protección de la información clasificada en el Programa Nacional de Seguridad Industrial. Si el soporte clasificado está sujeto a esta normativa, sigue los requisitos del contrato y las instrucciones de la agencia de seguridad competente. Consulta las secciones 117.15(g) y 117.18 y [NIST Rev. 2, sección 3.1.1, nota al pie 5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf).

{{< section-alias "aplicación-de-la-especificación-dod-522022-m" "cómo-se-utiliza-la-especificación-dod-522022-m" "ejemplos-de-software-de-saneamiento-de-datos-compatible-con-dod-522022-m" >}}

## Elige un método y una herramienta actuales

- **Disco duro magnético (HDD).** Una sobrescritura aprobada de todo el almacenamiento direccionable por el usuario cumple el método Clear (limpieza) cuando la política admite ese nivel. Si la política exige Purge (purga), elige una técnica aprobada que cubra las zonas requeridas del dispositivo.
- **SSD, unidad flash USB o tarjeta de memoria.** Las pasadas de sobrescritura normales no alcanzan las áreas de almacenamiento que el equipo anfitrión no puede direccionar. Si se exige Purge, usa una técnica aprobada y compatible con el dispositivo. Si no hay una técnica de Purge aprobada que esté disponible y sea verificable, aplica un método de destrucción aprobado.
- **Evidencias de la herramienta.** Comprueba el modelo exacto y la interfaz, las áreas de almacenamiento cubiertas, los errores notificados y los registros que genera la herramienta. Un perfil del fabricante o el número de pasadas por sí solos no demuestran el cumplimiento ni un saneamiento eficaz.

La [guía NIST Rev. 2 de saneamiento de soportes](/articles/nist-800-88-ways-of-sanitizing-removable-media/) explica cómo elegir entre Clear (limpieza), Purge (purga) y Destroy (destrucción), los requisitos previos del borrado criptográfico y las normas para dispositivos a las que remite la revisión 2.

{{< section-alias "cumplimiento-de-la-especificación-dod-522022-m" "conclusión" >}}

## Verifica el resultado antes de dar salida al soporte

Comprueba el estado de finalización y los errores o, si se destruyó el soporte, inspecciona los restos. Valida el resultado según tu política y los datos que debían sanearse. Registra el dispositivo, el método, la técnica y la herramienta, quien realizó la operación, la fecha, la evidencia de verificación, la decisión de validación y el destino del soporte. Mantén bajo custodia controlada los dispositivos cuyo saneamiento haya fallado mientras eliges otra técnica aprobada o escalas el caso. Consulta [NIST Rev. 2, secciones 4.5–4.6 y apéndice C](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf).

Por ejemplo, si tu política exige Purge antes de que una unidad flash USB salga de tu organización, un informe que confirme tres pasadas de escritura normales desde el equipo anfitrión no cumple el requisito. Si no dispones de una técnica Purge aprobada para el dispositivo, documenta el rechazo y aplica una destrucción aprobada antes de que salga de custodia.
