---
title: "Por qué tu receptor móvil RTK se queda en modo flotante"
date: 2026-12-29
lastmod: 2026-12-29
toc: true
draft: true
description: "Diagnostica un receptor RTK en modo flotante con la antigüedad de las correcciones, los mensajes RTCM y el estado del UM980."
genre: ["Navegación por satélite"]
tags: ["RTK", "GNSS", "UM980", "RTCM", "NTRIP", "Diagnóstico de GNSS"]
cover: "/img/cover/rtk-rover-stuck-in-float.webp"
coverAlt: "Ilustración de un receptor móvil GNSS, una estación de referencia y el flujo de correcciones entre ambos."
coverCaption: ""
---

Ayer, un equipo de topografía comprobó su UM980 en un punto de control conocido y obtuvo **RTK fijo**. Hoy, con el mismo punto y servicio de corrección, el receptor se queda en **flotante**. El cliente figura como conectado. ¿Conviene revisar el enlace de correcciones o mover la antena?

**Empieza por el receptor y alinea tres registros.** Compara los mensajes entrantes, la antigüedad de las correcciones que el receptor indica que usa y el estado de la solución. Si dejan de llegar tramas antes de que caiga el estado, sigue el recorrido de los datos. Si llegan observaciones compatibles y el receptor utiliza correcciones recientes, revisa el seguimiento de satélites y la adecuación de la referencia al lugar. El equipo es ficticio. La simulación enseña a interpretar las señales antes de cambiar el montaje.

## Por qué el mismo punto ya no da una solución fija

**El modo flotante describe la estimación de las ambigüedades de fase.** El receptor mide la fase de una onda de radio, pero desconoce al principio el número entero de longitudes de onda entre el satélite y la antena. El modo flotante estima esos valores como números reales. El modo fijo los resuelve como enteros. Influyen la continuidad del seguimiento, las mediciones comunes y la geometría de los satélites disponibles. En el mismo lugar, la geometría y la recepción cambian con el tiempo. [Fundamentos de RTK de la ESA](https://gssc.esa.int/navipedia/index.php/RTK_Fundamentals)

**La conexión, el uso de correcciones y la resolución de ambigüedades responden a preguntas diferentes.** La sesión puede seguir abierta aunque el puente deje de escribir en el receptor. Una trama completa puede contener datos atrasados. El receptor puede usar correcciones recientes y requerir todavía más mediciones de fase continuas. Contar satélites no indica cuáles ni qué frecuencias compartían ambos extremos. Compara los tres registros antes de intervenir.

## Sigue una observación desde la base hasta el receptor

**RTCM es el formato de datos. NTRIP es una forma de transportarlo.** La base o red entrega un flujo a un servidor de distribución. El cliente elige un flujo identificado por su punto de montaje y reenvía los bytes a la entrada de correcciones. Una radio también puede entregar RTCM directamente, sin servidor ni punto de montaje. Comprueba primero lo que recibe el equipo y sigue el recorrido hacia el origen según el resultado. [Descripción de NTRIP del BKG](https://igs.bkg.bund.de/ntrip/about)

Comprueba si el flujo usa una **estación de referencia virtual (VRS)**. Una VRS necesita la ubicación del receptor móvil, normalmente mediante mensajes NMEA GGA actualizados que envía el cliente. Si el proveedor requiere informes, verifica que le llegan. La copia saliente ayuda a seleccionar o generar la referencia. En el GGA guardado localmente se lee la calidad de la solución. En un enlace directo por radio, revisa la salida de la base y el enlace local. [Conexión y envío de GGA según Unicore](https://en.unicore.com/faq/)

**Observa la entrada antes de cambiar el montaje.** Captura pasivamente en el lado del receptor o registra exactamente lo que reenvía el puente e identifica ese lugar en el registro. Revisa por separado cableado, configuración serie y entrada elegida. Una captura en el servidor no prueba la entrega. Una captura en la salida del puente no prueba la aceptación por el receptor.

Usa un **decodificador RTCM 3 que compruebe la suma de cada trama**. Registra hora de llegada y tipo. Incluye la estación y la época de observación cuando estén presentes. El equipo busca estas señales.

| Qué llega | Qué revisar |
| --- | --- |
| **Coordenadas de referencia** | `1005` contiene las coordenadas de la antena de referencia. `1006` incluye su altura. Espera el intervalo previsto antes de declarar perdida una trama poco frecuente. |
| **Observaciones de fase** | Los mensajes multiseñal (MSM) agrupan observaciones por constelación. Por ejemplo, `1074` es MSM4 de GPS y `1094` es MSM4 de Galileo. Confirma la llegada regular de observaciones compatibles de señales seguidas en ambos lados. |
| **Tramas válidas con épocas repetidas** | Una marca reciente del equipo indica cuándo llegó la trama. Comprueba si avanzan las épocas internas para detectar observaciones atrasadas. |

**Parte del conjunto de mensajes configurado.** Usa la lista que especifica el proveedor. Verifica compatibilidad de formatos y señales. Compara identificadores entre tramas de coordenadas y observaciones de una misma referencia. Tras reconectar, registra cambios de estación o coordenadas y contrástalos con el comportamiento del proveedor o de la VRS. El [manual de comandos N4 de Unicore, revisión 1.14](https://en.unicore.com/uploads/file/Unicore%20Reference%20Commands%20Manual%20For%20N4%20High%20Precision%20Products_V2_EN_R1.14.pdf), apéndice 2, enumera los mensajes. La [descripción de la interfaz RTCM de u-blox](https://content.u-blox.com/sites/default/files/documents/u-blox-F9-HPS-1.30_InterfaceDescription_UBX-22010984.pdf) distingue las tramas verificadas de las que usa el receptor.

## Coloca la salida del receptor junto al registro de entrada

**Usa un solo reloj para las marcas temporales.** Registra el momento de cada trama y cada salida del receptor en el equipo que los recoge. Usa un colector común o sincroniza los registros. Distingue época de observación, momento de llegada y antigüedad diferencial informada. Compara épocas de una misma familia de mensajes para revisar la cadencia. Para medir el retardo absoluto, contempla las escalas temporales y los relojes usados.

Anota **el firmware, el flujo, los ajustes de los puertos y el montaje de la antena**. Aprovecha los registros existentes. Si faltan, solicita los mensajes desde el terminal y anota los ajustes previos para restablecerlos.

**Identifica el recorrido por los puertos serie.** UPrecise muestra los mensajes del receptor en el visor de flujo y recibe las correcciones con la herramienta RTCM. Si las aplicaciones no comparten un puerto, usa un único programa por puerto o una salida separada. Conserva la configuración guardada. [Instrucciones de UPrecise de Unicore](https://en.unicore.com/faq/)

1. **Calidad de la solución.** `GPGGA 1` solicita GGA a 1 Hz en el puerto actual. El comando usa GP, pero el manual muestra `$GNGGA`. Identifica el tipo GGA independientemente del prefijo. Divide por comas conservando los campos vacíos. Tras la cabecera, `qual` es el sexto valor o el elemento 7 si cuentas la cabecera. `4` es RTK fijo, `5` RTK flotante y `1` posicionamiento autónomo.
2. **Antigüedad informada.** `BESTNAVA 1` solicita el registro ASCII `BESTNAV` a 1 Hz. Tras el delimitador (`;`), `diff_age` de posición es el duodécimo valor separado por comas, justo después de la estación. El manual lo llama elemento 13 porque cuenta la cabecera. Usa el primer campo de antigüedad, distinto del correspondiente a velocidad. El cero en la antigüedad de posición significa que no se usa corrección diferencial. Consulta las secciones 7.2.3 y 7.5.22.

**Compara los tres registros muestra a muestra.** Anota si llegó una observación válida desde la muestra anterior y conserva las marcas de todas las tramas. Si una observación llega después de la muestra del receptor, compárala con la siguiente. Esto evita atribuir a un intervalo equivocado una caída de la solución.

## Ensaya una interrupción con la antena inmóvil

El equipo necesita saber cómo se manifiesta un problema de transporte. Coloca la antena fija a cielo abierto. Parte de una solución fija estable. Si el flujo actual sigue en **flotante**, ensaya con uno probado. Hazlo cuando ningún trabajo dependa de la posición del receptor.

1. **Registra la referencia.** Guarda un intervalo estable en calidad GGA `4`, observaciones recurrentes y la antigüedad normal. Espera la cadencia prevista de los mensajes de referencia.
2. **Interrumpe solo la ruta de correcciones.** Pausa el cliente o el puente y marca la última observación válida. Mantén activas la alimentación y la captura, con la antena y la base en su sitio. Fija de antemano un tiempo máximo seguro y reanuda al alcanzarlo. Si la calidad permanece en `4`, regístralo.
3. **Restablece el mismo flujo en directo.** Descarta las tramas antiguas en cola. Marca la primera observación reciente y el primer retorno sostenido a `4`, si ocurre. Repite con el mismo montaje. Puede volver directamente a fijo, pasar por flotante, seguir flotante o no cambiar si nunca perdió el fijo.

**Simulación por software.** Se usan eventos sintéticos etiquetados con tipos RTCM, sin tramas de un enlace físico, entrada del UM980 ni captura de campo. Se registran `1005` y `1074` en los segundos 0 y 9, solo `1074` en los demás segundos activos y ninguno del 4 al 8. Cada observación llega 0.4 segundos después de su época.

El modelo cambia a **flotante** con una antigüedad de 3 segundos y a **posicionamiento autónomo** con 5 segundos. Tras tres observaciones consecutivas desde la reanudación vuelve a **fijo**. Estos valores solo rigen en el simulador. Las transiciones del UM980 dependen del firmware, la configuración y las condiciones. La sección 4.44 documenta una antigüedad RTCM máxima configurable para RTK. Comprueba si aplica a tu versión, anota el ajuste disponible y consérvalo durante la prueba.

| Tiempo (s) | Eventos por tipo RTCM | Antigüedad (s) | Calidad GGA |
| --- | --- | --- | --- |
| 3 | `1074` | 0.4 | `4` |
| 6 | Ninguno | 3.4 | `5` |
| 8 | Ninguno | 0 | `1` |
| 9 | `1005`, `1074` | 0.4 | `5` |
| 11 | `1074` | 0.4 | `4` |

En el segundo 6 faltan tramas y aumenta la antigüedad. Eso indica **falta de correcciones nuevas**. El cero del segundo 8 indica que no se usa ninguna. El segundo 9 recupera una antigüedad baja pero mantiene la solución flotante. Usar solo la calidad GGA confundiría la interrupción del segundo 6 con la recuperación del 9.

## Decide qué cambiar y verifica el resultado

**En el caso ficticio, el cliente sigue conectado.** En la entrada del puente se observan épocas que avanzan y tramas con suma válida. En la entrada de correcciones del UM980 no llegan observaciones nuevas, aumenta la antigüedad y GGA sigue en flotante. El equipo revisa el reenvío y descubre que el puente se reconectó a otro puerto serie. Selecciona la entrada prevista. En el receptor vuelven a avanzar las épocas, la antigüedad indicada regresa al intervalo comprobado y la calidad GGA se mantiene en `4`. La antena permanece en su sitio.

- **No llegan tramas válidas nuevas.** Comprueba las entradas y salidas del puente y la entrada del receptor. Si hay observaciones nuevas en el puente, revisa selección de puerto, baudios y conexión. Si el puente no las recibe, revisa cliente, servidor, punto de montaje o radio. Con VRS, confirma el envío de GGA cuando corresponda.
- **Llegan tramas, pero la antigüedad sigue alta o marca cero sin solución fija.** Comprueba si avanzan las épocas. Verifica estación, coordenadas, tipos y señales comunes. Prueba un punto de montaje verificado en la misma zona con igual antena y configuración. Cambia una entrada cada vez.
- **El receptor usa correcciones recientes y sigue flotante.** Compara satélites y señales comunes. Prueba a cielo abierto, lejos de paredes, techos y vehículos. Revisa montaje, cable y bandas de la antena. Considera la cobertura de red y la distancia a la base física. Cuanto mayor sea la distancia, menos se parecen los efectos atmosféricos. Las reflexiones afectan la fase incluso cerca de la base. [Errores de RTK según la ESA](https://gssc.esa.int/navipedia/index.php/RTK_Fundamentals)

**Termina en el punto conocido.** Aplica un solo cambio y registra de nuevo las tres observaciones. Compara la posición con el punto en el sistema de referencia del proyecto. Comprueba altura de antena y tolerancia. En trabajos importantes, repite tras una inicialización independiente en un momento adecuado. El estado fijo indica una solución entera. El punto conocido comprueba si la posición sirve para el trabajo. En el caso ficticio se admiten diferencias de 3 cm horizontales y 5 cm verticales. Tras una nueva inicialización, la calidad GGA vuelve a mantenerse en `4` y la comparación con el punto cumple ambos límites. Quedan registrados el puerto correcto, las observaciones que vuelven a avanzar y la comparación con el punto. Guarda esos datos en tu trabajo. [Guías de campo de NOAA NGS para GNSS con una sola base](https://www.ngs.noaa.gov/PUBS_LIB/NGSRealTimeUserGuidelines.v2.1.pdf)

Si el problema está en tu estación, consulta la [guía de la base ESP32 y UM980 (en inglés)](https://simeononsecurity.com/guides/budget-diy-gps-gnss-base-station-setup-esp32-um980/) para verificar su salida de correcciones y el enlace al servidor de distribución.
