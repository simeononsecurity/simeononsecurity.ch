---
title: "Cómo recuperar archivos de una unidad USB que falla con GNU ddrescue"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: false
description: "Recupera archivos de una unidad USB que falla en Linux. Reanuda la creación de una imagen con GNU ddrescue mediante un archivo de mapa y verifica los archivos recuperados."
genre: ["Recuperación de datos", "Linux"]
tags: ["GNU ddrescue", "recuperación de archivos USB", "creación de imágenes de disco", "PhotoRec"]
cover: "/img/cover/recover-failing-usb-drive-ddrescue.webp"
coverAlt: "Una memoria USB junto a una unidad portátil, con una estela de luz azul entre ambas."
coverCaption: ""
---

¿Tu unidad USB da errores de lectura aunque Linux sigue mostrando la capacidad esperada? Si la unidad permanece conectada, **crea una imagen de toda la unidad con GNU ddrescue**. Guarda la imagen de disco (una copia de todo el dispositivo) y su archivo de mapa (un registro del progreso de la copia) en otra unidad física.

Reanuda la copia con el archivo de mapa y recupera los archivos desde la imagen. Si perder los archivos sería inaceptable, detente y acude a un servicio profesional de recuperación.

El ejercicio usa una imagen de 16 MiB con dos archivos conocidos. Copiarás el primer MiB, reanudarás la copia con el mismo archivo de mapa y verificarás los archivos recuperados con sus sumas SHA-256 originales.

## Decide si debes detenerte

**Detente y contacta con un servicio profesional de recuperación** si no hay una copia de seguridad y perder los archivos sería inaceptable. Haz lo mismo si el conector está dañado, la unidad se calienta más de lo normal, Linux muestra una capacidad incorrecta o el dispositivo se desconecta repetidamente. Desconecta la unidad una vez detenida la creación de la imagen. Evita volver a conectarla o intentar repararla repetidamente.

Intenta una primera pasada para crear la imagen si la unidad USB permanece conectada, muestra la capacidad esperada y aceptas el riesgo de perder datos. Mantén el origen desmontado. No formatees la unidad que falla, no repares su sistema de archivos ni guardes nada en ella. Consulta las [recomendaciones de seguridad de GNU ddrescue](https://www.gnu.org/software/ddrescue/manual/ddrescue_manual.html#Important-advice).

## Practica con una imagen desechable

Abre una terminal en Debian o Ubuntu con permisos de administrador para instalar las herramientas del ejercicio. El paquete se llama `gddrescue` y el comando para crear la imagen es `ddrescue`.

```bash
sudo apt install gddrescue dosfstools mtools
```

### Crea el origen y registra las sumas de comprobación

Abre una nueva sesión de terminal para el ejercicio. Tras crear el directorio temporal, todos los comandos se ejecutan con tu usuario habitual y usan archivos normales. El sistema de archivos FAT empieza al principio de la imagen, por lo que el ejercicio no requiere una tabla de particiones ni montar la imagen.

```bash
lab=$(mktemp -d) && cd "$lab" || exit 1
mkdir originals recovered
printf '123,456\n' > originals/REPORT.TXT
head -c 2097152 /dev/zero | LC_ALL=C tr '\000' 'A' > originals/SAMPLE.BIN
(cd originals && sha256sum REPORT.TXT SAMPLE.BIN) > SHA256SUMS

truncate -s 16M source.img
mkfs.fat source.img
mcopy -i source.img originals/REPORT.TXT originals/SAMPLE.BIN ::
```

### Copia el primer MiB y reanuda la copia

El primer comando limita la copia a **1 MiB**. Así sabes en qué punto se detendrá la copia de los datos de prueba en buen estado. El ejercicio no introduce errores de lectura.

```bash
ddrescue --no-scrape --size=1MiB source.img rescue.img rescue.map
ddrescuelog --show-status rescue.map
wc -c < rescue.img
```

La imagen debe tener 1.048.576 bytes. El archivo de mapa registra los intervalos que ddrescue ha copiado. Conserva **los mismos archivos de entrada, salida y mapa** y quita el límite de tamaño. Ddrescue omite los intervalos ya copiados y copia el resto. Consulta el [manual de GNU ddrescue](https://www.gnu.org/software/ddrescue/manual/ddrescue_manual.html#Algorithm).

```bash
ddrescue --no-scrape source.img rescue.img rescue.map
ddrescuelog --show-status rescue.map
wc -c < rescue.img
cmp source.img rescue.img
```

Si las imágenes coinciden, el tamaño será de 16.777.216 bytes y `cmp` no mostrará nada. Una unidad real puede tener intervalos ilegibles. Para que la imagen esté completa, el total `rescued` del mapa debe coincidir con el tamaño del origen, y `non-tried`, `non-trimmed`, `non-scraped` y `bad-sector` deben ser cero. Que la ejecución termine no basta para confirmar que la imagen está completa.

### Extrae y verifica ambos archivos

Lee los archivos de `rescue.img` y escríbelos en el directorio separado `recovered`. Comprueba allí las sumas con la lista creada a partir de los originales.

```bash
mcopy -i rescue.img ::REPORT.TXT recovered/REPORT.TXT
mcopy -i rescue.img ::SAMPLE.BIN recovered/SAMPLE.BIN
(cd recovered && sha256sum -c ../SHA256SUMS)
```

En la salida en inglés, ambas líneas deben terminar en `OK`. Si una suma no coincide o falta un archivo, la verificación ha fallado. En una recuperación real sin sumas previas, abre o prueba los archivos recuperados en un medio de almacenamiento en buen estado. Abrirlos correctamente ofrece menos garantías que comprobar que las sumas coinciden.

## Crea una imagen de la unidad que falla en Linux

### Verifica el origen y el destino

Identifica el **dispositivo USB completo** por el tipo de conexión, el modelo, el número de serie si está disponible y el tamaño. Para crear la imagen, usa la entrada del disco, por ejemplo `/dev/sdb`. Desmonta todas las particiones montadas del origen con el gestor de archivos o con `umount`. Confirma que ni el origen ni sus particiones muestran puntos de montaje.

```bash
lsblk -o NAME,SIZE,MODEL,SERIAL,TRAN,TYPE,MOUNTPOINTS
ls -l /dev/disk/by-id/
```

Usa **otra unidad física** con espacio para toda la capacidad de la unidad USB y para los archivos recuperados. Elige un sistema de archivos que admita una imagen de ese tamaño. Sustituye `/mnt/healthy` por el punto de montaje real del destino. Comprueba qué dispositivo del árbol que muestra `lsblk` corresponde al origen indicado por `findmnt`.

Por ejemplo, si `findmnt` muestra `/dev/sdc1`, comprueba que `lsblk` enumera esa partición bajo `/dev/sdc` y que la unidad USB que falla es otro dispositivo, como `/dev/sdb`. Detente si falta el punto de montaje o si no puedes confirmar que el destino está en otra unidad física.

```bash
findmnt --mountpoint /mnt/healthy
df -h /mnt/healthy
```

Asigna a `source` el enlace verificado al dispositivo completo en `/dev/disk/by-id/`, sin sufijo de partición. Define `recovery` en la unidad en buen estado. Crea un directorio nuevo para cada dispositivo USB. Si no puedes crearlo o no tienes certeza sobre el enlace de origen, detente y verifica las rutas.

```bash
source=/dev/disk/by-id/REPLACE_WITH_VERIFIED_USB_ID
recovery=/mnt/healthy/usb-recovery
lsblk -o NAME,SIZE,MODEL,SERIAL,TRAN,TYPE,MOUNTPOINTS -- "$source"
mkdir -- "$recovery"
```

### Ejecuta la primera pasada

Comprueba el orden de los argumentos antes de confirmar. El origen va primero, el archivo de imagen segundo y el archivo de mapa tercero. `--no-scrape` omite la fase de lectura minuciosa para que ddrescue dedique menos esfuerzo a las zonas difíciles durante la primera pasada.

```bash
sudo ddrescue --ask --no-scrape "$source" "$recovery/usb.img" "$recovery/usb.map"
ddrescuelog --show-status "$recovery/usb.map"
```

Si necesitas detenerte, pulsa **Ctrl+C** y deja que ddrescue guarde el archivo de mapa y termine. Antes de reanudar, vuelve a confirmar la identidad del dispositivo y su estado de montaje. Ejecuta el mismo comando con la misma imagen y el mismo archivo de mapa. Mantén ambos juntos durante la recuperación y después. Consulta las [opciones de GNU ddrescue](https://www.gnu.org/software/ddrescue/manual/ddrescue_manual.html#Invoking-ddrescue).

### Recupera los archivos desde la imagen

Si tu herramienta de recuperación lee el sistema de archivos de la imagen, intenta copiar los archivos conservando los nombres y las carpetas. Usa una herramienta que abra la imagen en modo de solo lectura. Trabaja sobre una copia de la imagen si vas a intentar reparar el sistema de archivos.

Si no se puede leer el sistema de archivos, prueba **PhotoRec** con la imagen. En Debian o Ubuntu, instala el paquete `testdisk` para obtener el comando `photorec`. PhotoRec busca firmas de archivos y normalmente no conserva los nombres originales ni la estructura de directorios.

```bash
mkdir -- "$recovery/photorec-output"
photorec "$recovery/usb.img"
```

Selecciona la partición correspondiente en la imagen y elige **Search** (Buscar). Elige **Other** (Otro) para FAT, exFAT o NTFS. Si PhotoRec ofrece **Whole** (Completa) para un sistema de archivos dañado, elige esa opción para examinar toda la partición seleccionada.

Selecciona `photorec-output` en la unidad en buen estado. PhotoRec guarda los archivos recuperados en carpetas `recup_dir.*`. Consulta la [guía paso a paso de PhotoRec](https://www.cgsecurity.org/wiki/PhotoRec_Step_By_Step) para ver las pantallas de selección.

### Decide si conviene volver a leer las zonas ilegibles

Comprueba los archivos recuperados antes de volver a leer la unidad USB. Si aún faltan archivos esenciales y la unidad se mantiene estable, confirma la identidad del origen y su estado de montaje antes de intentar una pasada adicional. Este comando también permite la fase de lectura minuciosa. El número de reintentos no limita el tiempo.

```bash
sudo ddrescue --ask --retry-passes=1 "$source" "$recovery/usb.img" "$recovery/usb.map"
ddrescuelog --show-status "$recovery/usb.map"
```

Detente si la unidad empieza a desconectarse, se calienta o empeoran los problemas de lectura. Si ddrescue recupera más datos, repite la extracción en un directorio de salida nuevo para conservar los archivos anteriores. Recurre a un servicio profesional si los archivos pendientes lo justifican.

## Conserva los archivos recuperados y verificados

Copia los archivos recuperados que hayas verificado en otra ubicación en buen estado. Mantén juntos la imagen y el archivo de mapa hasta que hayas comprobado los archivos que necesitabas. Para otras plataformas y situaciones, consulta la [comparativa de herramientas de recuperación de datos](/articles/best-data-recovery-tools-recover-lost-files/).
