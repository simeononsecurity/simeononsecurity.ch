---
title: "NIST SP 800-88 Rev. 2: guía de saneamiento de medios"
date: 2023-02-11
lastmod: 2026-12-31
toc: true
draft: false
description: "Elige Clear, Purge o Destroy para discos duros, SSD y memorias flash extraíbles. Verifica y documenta el resultado."
tags: ["Saneamiento de medios", "NIST SP 800-88", "Discos duros", "SSD", "Memorias USB", "Discos ópticos", "Seguridad de datos"]
cover: "/img/cover/An_image_of_a_person_holding_a_USB_flash_drive_with_a_shreder.webp"
coverAlt: "Una persona sostiene una memoria USB cerca de una trituradora"
coverCaption: ""
---

Los archivos sensibles pueden seguir siendo recuperables en algunos discos duros, SSD y memorias USB retirados tras un borrado normal o un formateo rápido. ¿Cómo sanear tu dispositivo antes de reutilizarlo o desecharlo? Elige **Clear, Purge o Destroy** según la tecnología de almacenamiento, la sensibilidad de los datos, el destino y la política de tu organización. [NIST SP 800-88 Rev. 2](https://csrc.nist.gov/pubs/sp/800/88/r2/final) sustituyó a la revisión 1 en septiembre de 2025.

{{< section-alias "por-qué-sanitizar-los-soportes-extraíbles" "métodos-de-destrucción-de-nist-800-88-revision-1" "destrucción-física" "clear-borrado" "purge-purga" >}}

## Limpieza, purga y destrucción

- **Limpieza (Clear).** Aplica técnicas lógicas a todas las ubicaciones de almacenamiento direccionables por el usuario. Protege frente a técnicas simples y no invasivas de recuperación a través de la interfaz de usuario.
- **Purga (Purge).** Hace inviable recuperar datos con técnicas de laboratorio de última generación y deja el medio en un estado potencialmente reutilizable. Da prioridad a la purga cuando sea posible. Según el dispositivo, una técnica aprobada puede emplear un comando específico de sobrescritura, borrado de bloques o borrado criptográfico. Repetir una sobrescritura desde el equipo anfitrión no convierte la limpieza en purga.
- **Destrucción (Destroy).** Hace inviable la recuperación con técnicas de laboratorio de última generación e impide volver a usar el medio para almacenamiento. Usa equipos aprobados y un proceso apropiado para el medio.

La Rev. 2 establece el marco de decisión y de evaluación. Para las técnicas de cada dispositivo, consulta [IEEE 2883](https://standards.ieee.org/ieee/2883/10277/) u otra norma aceptada por tu organización. Comprueba el modelo exacto y la interfaz según el procedimiento aprobado.

## Elige una técnica según el medio

- **Disco duro magnético (HDD).** Si la política acepta la limpieza, aplica una sobrescritura aprobada a todas las ubicaciones que el usuario puede direccionar. Para la purga, usa una técnica aprobada propia del dispositivo con cobertura documentada de áreas fuera del alcance de las escrituras normales, como los sectores reasignados. La desmagnetización aprobada es una opción para discos compatibles si no necesitas reutilizarlos.
- **SSD.** La nivelación del desgaste, el espacio de reserva y los bloques reasignados limitan el alcance de las escrituras del equipo anfitrión. Para la purga, usa una técnica aprobada que el dispositivo admita, como el borrado de bloques o el borrado criptográfico si cumple sus requisitos. La desmagnetización no funciona en los SSD.
- **Memoria USB o tarjeta de memoria.** Si la política acepta la limpieza, usa una técnica aprobada que cubra todo el espacio direccionable por el usuario. Comprueba si el dispositivo y la conexión concretos dan acceso a una técnica de purga aprobada. Si la purga es obligatoria y no hay una técnica aprobada que esté disponible y sea verificable, usa un proceso de destrucción aprobado.
- **Disco óptico.** Si ninguna técnica lógica aprobada ofrece la protección requerida, como al tratar un CD, DVD o disco Blu-ray grabable una sola vez, usa un proceso de destrucción aprobado para medios ópticos.

Usa el **borrado criptográfico** solo si un cifrado adecuado protegió todos los datos objetivo desde el principio o desde el último saneamiento eficaz, y el procedimiento sanea todas las copias de claves pertinentes, incluidas las copias de seguridad recuperables y las depositadas en custodia. Comprueba las garantías de la implementación y la cobertura de las claves. Consulta la [Rev. 2, sección 3.2](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf).

{{< section-alias "conclusión" >}}

## Verifica, valida y documenta

1. **Verifica la ejecución.** Comprueba si terminó el proceso, los errores, las anomalías y el estado del dispositivo. En caso de destrucción, inspecciona los restos y confirma qué equipo se usó.
2. **Valida el resultado.** Decide si la técnica y las pruebas satisfacen el nivel de protección requerido. Si la validación falla, conserva el dispositivo bajo custodia controlada y usa otra técnica aprobada o un método más riguroso.
3. **Registra el destino.** Anota el identificador del dispositivo, el tipo de medio, el método, la técnica, el operador, la fecha, las pruebas de verificación, la decisión de validación y el destino. Consulta la [Rev. 2, secciones 4.5–4.6 y apéndice C](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-88r2.pdf).

Supón que un SSD con datos sensibles va a salir de tu organización. Si la política exige purga y el modelo admite un borrado de bloques aprobado, registra el resultado del comando y valida su cobertura antes de entregar el equipo. Si el dispositivo informa de un error y no queda otra técnica de purga aprobada, mantenlo bajo custodia hasta su destrucción aprobada y registra el destino final.

Si una herramienta ofrece un perfil de sobrescritura antiguo, comprueba su cobertura real y su aprobación antes de elegir un método. Consulta la [historia de los perfiles de sobrescritura DoD 5220.22-M](/articles/dod-5220.22-m-data-sanitization-summarized/).
