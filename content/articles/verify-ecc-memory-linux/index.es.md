---
title: "Cómo comprobar la memoria ECC en Linux"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Comprueba si ECC está activo en Linux. Revisa el hardware, el firmware y los contadores de errores de memoria."
genre: ["Guías de hardware","Fiabilidad del sistema"]
tags: ["Memoria ECC","Linux","EDAC","Errores de memoria","Laboratorio doméstico"]
cover: "/img/cover/ecc-memory-linux-diagnostics.webp"
coverAlt: "Ilustración de un módulo de memoria sobre una placa base oscura con pistas de color cian"
coverCaption: ""
---

Para comprobar si la **memoria ECC** está activa en Linux, verifica la combinación de componentes, consulta el modo de memoria activo en el firmware y busca registros de errores de memoria en el sistema. Un contador legible en cero significa que no se registraron errores de ese tipo para ese controlador durante el intervalo de recuento. Si faltan los contadores, la notificación de errores en Linux queda sin verificar.

Haz las comprobaciones en el **equipo físico** de tu laboratorio doméstico o en el dispositivo de almacenamiento conectado a la red (NAS). Una máquina virtual solo ve los componentes y los datos de diagnóstico que expone el hipervisor. La [explicación sobre la memoria ECC](/articles/the-role-of-ecc-memory-in-mitigating-data-corruption/) describe cómo la corrección de errores protege los datos.

## Comprueba el hardware y el firmware

Contrasta con la documentación del fabricante los modelos exactos de **procesador y placa base o NAS, así como las referencias de los módulos de memoria instalados**. Comprueba el tipo de módulo admitido y qué ranuras deben ocuparse. Busca una confirmación explícita de que tu combinación de procesador y memoria admite ECC a nivel de sistema. El ECC integrado en cada chip DDR5 actúa dentro del chip DRAM y deja fuera el enlace con el controlador de memoria. [Explicación de Kingston sobre el ECC integrado en los chips DDR5](https://www.kingston.com/en/blog/pc-performance/ddr5-overview)

En la **BIOS o UEFI**, consulta el modo de memoria activo si el fabricante lo muestra. Anota la versión del firmware y el valor exacto que aparece. Si la placa solo muestra `Auto`, consulta la descripción del fabricante para tu configuración. Una entrada del inventario no determina qué modo está activo.

Usa [dmidecode](https://www.nongnu.org/dmidecode/) para leer **SMBIOS**, el inventario de hardware que proporciona el firmware. El tipo 16 describe el conjunto físico de memoria. El tipo 17 describe los dispositivos de memoria instalados. Lee la referencia de cada ranura ocupada y compara el ancho de datos (`Data Width`) con el ancho total (`Total Width`) cuando aparezcan ambos valores.

```sh
sudo dmidecode --type 16
sudo dmidecode --type 17
```

Un **tipo de corrección de errores (`Error Correction Type`)** de tipo 16 con valor `Multi-bit ECC` indica que, según el firmware, el conjunto admite ECC multibit. Un ancho total superior al ancho de datos aporta otro indicio. Antes de sacar conclusiones, confirma el modo configurado con datos del firmware o del controlador. [Especificación SMBIOS, tipos 16 y 17](https://www.dmtf.org/sites/default/files/standards/documents/DSP0134_3.9.0.pdf)

## Consulta los datos de errores de memoria en Linux

En Linux, **EDAC** significa detección y corrección de errores. Un controlador compatible con la notificación de errores muestra los controladores de memoria como `mc0`, `mc1`, etc. Ejecuta esta comprobación de solo lectura en un intérprete POSIX como `sh`. [Documentación de EDAC en Linux](https://docs.kernel.org/driver-api/edac.html)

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

**`ce_count`** cuenta los errores corregibles. **`ue_count`** cuenta los errores incorregibles. Usa **`seconds_since_reset`** para interpretar el intervalo de recuento si el controlador expone este campo. Si existe, `dimm_edac_mode` dentro de un directorio `dimm*` o `rank*` indica el modo que el controlador comunica para el módulo o rango correspondiente. [Interfaz sysfs de EDAC en Linux](https://www.kernel.org/doc/Documentation/ABI/testing/sysfs-devices-edac)

Si el bucle no muestra recuentos aprovechables, revisa el **registro del núcleo del arranque actual**. Si el equipo usa systemd, ejecuta el comando siguiente. En los demás casos, consulta el registro del núcleo con `sudo dmesg`. Busca un aviso que mencione expresamente la memoria. Un mensaje de inicio del controlador o un error genérico de hardware no confirma la notificación de errores de memoria.

```sh
sudo journalctl -k -b --no-pager | grep -Ei 'EDAC|GHES|APEI|hardware error|ECC'
```

En algunos sistemas, **el firmware recibe primero los errores** y envía un registro del error al sistema operativo. Busca una sección de memoria en ese registro. Lee la entrada con su contexto en el registro completo y consulta el registro de gestión de hardware si el sistema dispone de uno. La ausencia de avisos no confirma la entrega de eventos. Si falla el acceso al registro, anota el fallo por separado. [Formato de los registros de errores del firmware en Linux](https://docs.kernel.org/firmware-guide/acpi/apei/output_format.html)

## Compara dos equipos de un laboratorio doméstico

Estos **ejemplos ilustrativos** muestran cómo interpretar la misma declaración del inventario del firmware con distintas pruebas en Linux.

| Prueba | Equipo A, contadores en Linux | Equipo B, sin contadores aprovechables |
| --- | --- | --- |
| Hardware | El fabricante admite el procesador, la placa y los módulos DIMM instalados | El fabricante admite el procesador, la placa y los módulos DIMM instalados |
| Firmware | SMBIOS indica `Multi-bit ECC`. El firmware muestra el modo ECC activo | SMBIOS indica `Multi-bit ECC`. El modo activo no está disponible |
| Linux | `mc0/ce_count 0` y `mc0/ue_count 0` | Sin recuentos EDAC legibles ni registros de errores de memoria del arranque actual |
| Resultado | El firmware indica que ECC está activo. Los contadores de Linux están disponibles y registran cero errores | Compatibilidad con ECC documentada. Modo activo y notificación en Linux sin verificar |

*En el equipo A, el cero describe el intervalo observado. En el equipo B, anota las pruebas que faltan y consulta el mecanismo de notificación documentado por el fabricante.*

## Guarda tu lista de comprobación

- **Hardware:** Anota los modelos del procesador y de la placa o NAS, así como las referencias de los módulos DIMM instalados. Guarda la configuración admitida por el fabricante.
- **Firmware:** Anota por separado la versión del firmware, el modo de memoria activo si aparece y el tipo de corrección de SMBIOS.
- **Linux:** Anota la versión del núcleo que devuelve `uname -r`, el nombre del controlador de memoria, los recuentos de CE y UE, el tiempo desde el reinicio del contador si está disponible y los registros de errores específicos de memoria.
- **Decisión:** Registra por separado si ECC está activo y si Linux notifica errores. Guarda una referencia inicial con fecha. Si se repiten los errores corregidos, compara las lecturas dentro del mismo intervalo de recuento y sigue el diagnóstico del fabricante.
