---
title: "¿Aporta la prueba de entrenamiento de NEB resultados útiles para la ciencia?"
date: 2026-11-28
lastmod: 2026-11-28
toc: true
draft: false
description: "Evalúa la cadena de bloques de NEB a partir de sus modelos Kepler y TESS, un control fallido con estrellas de menor brillo y las pruebas necesarias para respaldar su uso científico a largo plazo."
genre: ["Cadena de bloques", "Aprendizaje automático", "Astronomía"]
tags: ["Neural Engine Byte", "prueba de entrenamiento de NEB", "Kepler", "TESS", "clasificadores astronómicos", "prueba de trabajo útil"]
cover: "/img/cover/neb-tess-eclipse-control.webp"
coverAlt: "Comparación de 56 señales marcadas como posibles eclipses en curvas de luz reales con 319 en el control con el signo invertido."
coverCaption: ""
---

Neural Engine Byte (NEB) produce **modelos disponibles para su inspección independiente**. Su prueba publicada más sólida también muestra dónde deja de ser útil el modelo. Al evaluar señales de telescopio reservadas para la prueba, el modelo de NEB para analizar datos del Satélite de Sondeo de Exoplanetas en Tránsito (TESS) detectó 223 de 250 eclipses. En una muestra de estrellas de menor brillo, el mismo modelo marcó más eclipses en un control de ruido que en las observaciones reales. Para un astrónomo, estos resultados justifican probar un modelo gratuito. Para un minero que sopesa el coste de años de consumo eléctrico, sigue sin demostrarse que haya demanda para los resultados. [Experimento y control del proyecto con TESS](https://github.com/SilasEigen/neb/blob/v1.0.11/science/tess-faint/README.md)

## Qué queda tras un bloque con la prueba de entrenamiento de NEB

La **prueba de entrenamiento** vincula el derecho a optar a una recompensa de minería con un cálculo sobre los datos de entrenamiento. NEB usa aritmética de números enteros para que los demás nodos reproduzcan el resultado con exactitud. Una función hash llamada BLAKE3 convierte el resultado y la clave del intento en un boleto numérico. Alcanzar el umbral menos exigente de la red genera una participación válida. Alcanzar el umbral más estricto del bloque permite al minero proponer un bloque. [Reglas de participación de NEB](https://github.com/SilasEigen/neb/blob/v1.0.11/spec/shares.md)

La red principal de NEB se puso en marcha el 18 de noviembre de 2026 con dos **clasificadores**, pequeñas redes neuronales entrenadas para asignar etiquetas a las señales. El modelo Kepler distingue los posibles tránsitos planetarios de los falsos positivos. Un tránsito es una disminución del brillo de una estrella cuando un objeto pasa por delante de ella. El modelo TESS distingue las señales que parecen eclipses de las señales espurias. Cada modelo tiene sus propios pesos, los valores numéricos que aprende durante el entrenamiento. Los bloques alternan entre los dos conjuntos de datos. [Especificación de la red principal](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/mainnet.md) · [Arquitectura de los modelos](https://github.com/SilasEigen/neb/blob/v1.0.11/spec/nebhash-v2.md)

| De una GPU a un modelo reutilizable | Qué establece el protocolo |
|---|---|
| **Intento** | Una cabecera candidata selecciona 16 muestras. Su gradiente de entrenamiento, que representa un ajuste propuesto de los pesos, contribuye a determinar un boleto de sorteo. |
| **Participación en la cadena** | Un boleto que alcanza el umbral de participación de la red reúne los requisitos para su inclusión. Las participaciones que usa un grupo de minería para su contabilidad tienen un umbral menos exigente y cumplen otra función. |
| **Actualización del modelo** | Un bloque enumera las participaciones de la ronda anterior que cumplen los requisitos. Los nodos reproducen su contribución y actualizan los pesos correspondientes. Si la lista está vacía, los pesos se mantienen. |
| **Exportación** | Un nodo ofrece acceso a los datos del modelo mediante la llamada `getmodel`. Los investigadores usan instantáneas del modelo para puntuar otras observaciones y comparar métodos. |

La distinción importa al valorar el coste de la electricidad. Para un estado fijo del modelo, los mineros guardan en caché los cálculos exactos de cada muestra y los reutilizan en intentos posteriores. Más intentos dan más oportunidades de ganar. El aprendizaje no aumenta necesariamente en la misma proporción. El consenso verifica el cálculo. La **validación independiente** mide el valor científico. [Reglas de participación y actualización](https://github.com/SilasEigen/neb/blob/v1.0.11/spec/shares.md) · [Documento técnico sobre reutilización y supuestos](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/whitepaper.md) · [Interfaz del nodo](https://github.com/SilasEigen/neb/blob/v1.0.11/spec/node.md)

## Dónde se sostienen los resultados astronómicos

El proyecto evaluó la instantánea de su modelo TESS en el **bloque 11 457** con 1860 señales reservadas fuera del entrenamiento. Una regla que clasifica todas las señales como espurias acierta en el 86.6% de los casos porque esas señales predominan en la muestra. NEB alcanzó un 95.0%. El recuento de errores aporta más información que la tasa global de aciertos. [Evaluación de TESS y preparación de los datos](https://github.com/SilasEigen/neb/blob/v1.0.11/science/tess-faint/README.md)

| En las señales reservadas para la evaluación | Resultado |
|---|---:|
| **Eclipses conocidos identificados** | 223 de 250 |
| **Eclipses conocidos sin detectar** | 27 de 250 |
| **Señales espurias marcadas para revisión** | 66 de 1610 |
| **Proporción de detecciones que corresponden a eclipses conocidos** | 223 de 289, alrededor del 77% |

En una muestra de **1977 estrellas de menor brillo** procesada con otro flujo de trabajo, un control reveló una debilidad. El equipo invirtió el signo de cada curva de luz. Una caída real de brillo se convierte así en un pico. Aun así, el modelo clasificó como eclipses 319 señales en las curvas invertidas y solo 56 en las curvas reales. Enviar a un astrónomo todas las detecciones del modelo consumiría en vano parte del escaso tiempo de revisión disponible para esta muestra. [Control con estrellas de menor brillo](https://github.com/SilasEigen/neb/blob/v1.0.11/science/tess-faint/README.md#the-control)

El proyecto examinó después los píxeles de las imágenes originales para comprobar dónde se originaba cada caída de brillo. En dos ejecuciones, el equipo informó de **seis binarias eclipsantes**, pares de estrellas que pasan una por delante de la otra. Cinco ya figuraban en catálogos. La comprobación de los píxeles aportó la evidencia decisiva. El programa independiente `neb-sky` examina más curvas de luz mediante hilos de ejecución de la CPU. Los programas de minería del proyecto también ofrecen esta búsqueda como función opcional. Minar un bloque por sí solo no demuestra que se haya participado en la búsqueda. [Resultados del proyecto](https://github.com/SilasEigen/neb/blob/v1.0.11/science/tess-faint/README.md) · [Publicación de la herramienta de búsqueda astronómica](https://github.com/SilasEigen/neb/releases/tag/v1.0.11)

## ¿Qué haría viable a NEB a largo plazo?

- **Uso científico.** Entrega a un equipo independiente un modelo con pesos fijos, estrellas que el modelo no haya visto y un presupuesto fijo para la revisión. Compara cuántos candidatos recupera por hora frente a un clasificador convencional o una búsqueda que comience por los píxeles. Publica los casos omitidos y las falsas alarmas junto con los aciertos. Una prueba anterior con Kepler ilustra el riesgo. En una comprobación a ciegas con el modelo anterior de la red de pruebas en el bloque 1428, la búsqueda recuperó 17 señales planetarias conocidas y el clasificador marcó nueve como planetarias. [Recuperación a ciegas con Kepler](https://github.com/SilasEigen/neb/blob/v1.0.11/science/kbonus/README.md)
- **Valor de la cadena de bloques.** Compara NEB con un entrenamiento convencional sobre los mismos datos públicos. Usa la misma métrica de evaluación en datos reservados y mide el consumo eléctrico en la toma de corriente. Un historial reproducible de los pesos facilita que un tercero audite el resultado. Si un entrenamiento más barato lograra un filtrado igual o mejor, se debilitaría el argumento económico a favor de financiar el trabajo mediante la minería. [Documento técnico de NEB](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/whitepaper.md)
- **Seguridad y financiación a largo plazo.** NEB aspira a producir un bloque por minuto, empezó con 20 NEB por bloque, destina el 5% del subsidio al proyecto y reduce ese subsidio a la mitad cada 450 000 bloques. Haz un seguimiento de los mineros independientes, los ingresos por comisiones y la continuidad del uso de los modelos a medida que disminuya el subsidio. Que el token se negocie y haya un programa de minería operativo no demuestra que existan clientes recurrentes ni que la red resista la concentración de la minería. [Parámetros de consenso](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/mainnet.md) · [Supuestos de seguridad del proyecto](https://github.com/SilasEigen/neb/blob/v1.0.11/docs/whitepaper.md)

NEB merece **ponerse a prueba en investigación**. Una inversión minera a largo plazo exige pruebas más sólidas. El resultado que vale la pena seguir es que un grupo externo use una instantánea publicada para recuperar más señales reales con un presupuesto fijo. Para probar la red por tu cuenta, consulta la [guía de minería en grupo de NEB](/articles/how-to-mine-neb/). Para calcular el coste del experimento, consulta la [comparación entre NEB y Pearl con tres RTX 3070](/articles/neb-vs-pearl-rtx-3070-mining-profitability/).
