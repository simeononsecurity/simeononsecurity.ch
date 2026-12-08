---
title: "Crear un laboratorio doméstico de IT en 2026"
draft: false
toc: true
date: 2026-07-22
lastmod: 2026-12-08
description: "En 2026, un laboratorio doméstico de IT bien documentado es lo más importante que puedes construir para tu carrera. Las certificaciones son casillas. Tu laboratorio demuestra que sabes hacer el trabajo de verdad."
tags: ["laboratorio doméstico de IT 2026", "crear un laboratorio doméstico de IT", "laboratorio doméstico para la carrera", "portafolio de IT con laboratorio doméstico", "laboratorio doméstico con Proxmox", "laboratorio doméstico para buscar empleo", "montaje de un laboratorio de IT", "documentación del laboratorio doméstico", "laboratorio doméstico en GitHub", "prueba de trabajo en una carrera de IT"]
coverAlt: "Un montaje moderno de laboratorio doméstico de IT con varios servidores y una estación de trabajo, con máquinas virtuales en las pantallas y un monitor de pared que muestra paneles de monitorización, todo sobre un fondo oscuro."
coverCaption: ""
cover: "/img/cover/it-home-lab-setup-2026-portfolio.webp"
---

[Haz clic aquí para volver al Manual de carrera en IT](/it-career-playbook-start/)

**Un laboratorio doméstico bien gestionado y documentado es lo más importante que puedes construir para tu carrera en IT en 2026.** No una certificación. No un título. No un aval en LinkedIn. Un entorno real, en funcionamiento y documentado que demuestra que has desplegado sistemas, los has roto, los has arreglado, los has automatizado y has aprendido de cada incidente. *En la era de los currículums generados con IA y la inflación de credenciales, el laboratorio doméstico es lo único que no se puede falsificar.*

## Por qué el laboratorio doméstico importa más que nunca en 2026

**La IA ha cambiado lo que significa estar cualificado.** La IA generativa puede escribir un currículum convincente para cualquiera. Las herramientas de tutoría con IA pueden ayudar a alguien a aprobar un examen de CompTIA sin tocar nunca hardware real. Los responsables de contratación han visto el resultado: una avalancha de candidatos que saben describir cómo funciona algo pero no saben solucionarlo cuando falla en un sistema en vivo.

El laboratorio doméstico corta esto de raíz. Cuando te sientas en una entrevista y describes:

- "Mi clúster de Proxmox tuvo un evento de corrupción de un pool de almacenamiento tras un scrub de ZFS fallido. Así lo diagnostiqué, restauré desde la copia de seguridad y escribí el análisis posterior."
- "Automaticé el 90 % de mi aprovisionamiento de usuarios con Ansible y Vault. Aquí está el repositorio."
- "Ejecuté un SIEM Wazuh con reglas de detección personalizadas y documenté tres ciclos de ajuste de falsos positivos."

Eso es algo que ninguna IA escribió por ti. Los entrevistadores lo saben. El laboratorio doméstico es tu prueba de trabajo.

## El cambio de mentalidad: el laboratorio como práctica continua

No construyas un laboratorio doméstico una vez para una certificación y lo abandones. Es el modelo mental equivocado. Piensa en el laboratorio doméstico como tu entorno de práctica profesional permanente: algo que amplías, rompes, reconstruyes, documentas y evolucionas de forma continua durante toda tu carrera.

Los mejores laboratorios domésticos de 2026 se parecen a esto:

- **Siempre en marcha**: los servicios están activos, monitorizados y generan alertas.
- **Documentado de forma continua**: cada cambio importante se documenta con un runbook o un informe de incidente.
- **Con control de versiones**: las configuraciones de infraestructura y los scripts viven en un repositorio git.
- **Referenciado en público**: tu GitHub o tu sitio de portafolio enlaza la documentación y los diagramas de arquitectura.
- **Roto y arreglado a propósito**: introduces fallos de forma intencionada para practicar la respuesta a incidentes.

## Qué construir (según tu objetivo de carrera)

### Ruta de soporte técnico / administración de sistemas

| Componente | Qué construir | Por qué importa |
|---|---|---|
| **Hipervisor** | Clúster de Proxmox VE (2–3 nodos) | La experiencia con varios nodos es lo que se parece a producción |
| **Active Directory** | Dominio de Windows Server 2022 con GPO, estructura de OU y directivas de grupo | AD está en todas las empresas, conócelo a fondo |
| **Servidores Linux** | VM de Ubuntu y Rocky Linux con servicios reales (Nginx, Samba, SSH endurecido) | Linux está en todo |
| **Monitorización** | Zabbix o una pila Grafana + Prometheus que monitorice todas las VM | La observabilidad es una habilidad obligatoria |
| **Copias de seguridad** | Veeam o Proxmox Backup Server con procedimientos de restauración probados | Las copias sin probar no son copias |
| **Sistema de tickets** | Freshdesk u osTicket en una VM | Practica el flujo de trabajo en el que vivirás en el trabajo |
| **Red** | VLAN, cortafuegos pfSense u OPNsense, switch gestionable, IDS | Segmentación de red y análisis de tráfico reales |

### Ruta de cloud / DevOps

| Componente | Qué construir | Por qué importa |
|---|---|---|
| **IaC** | Recursos de AWS o Azure gestionados con Terraform en una cuenta de nivel gratuito | IaC ya es la base, no conocerla es una mala señal |
| **CI/CD** | Canalización de GitHub Actions o GitLab CI para al menos un servicio desplegado | Las canalizaciones automatizadas son el mínimo exigible |
| **Contenedores** | Laboratorio con Docker Compose que avance a k3s o K8s | La orquestación de contenedores es obligatoria en la mayoría de empresas de cloud |
| **Monitorización** | Nivel gratuito de Datadog o Prometheus/Grafana autoalojado | No despliegues nada que no puedas observar |
| **Gestión de secretos** | HashiCorp Vault | Las credenciales codificadas en tus repositorios terminarán con las entrevistas |

### Ruta de seguridad

| Componente | Qué construir | Por qué importa |
|---|---|---|
| **SIEM** | Wazuh o Security Onion recogiendo datos de todos los activos del laboratorio | La fatiga de alertas y el ajuste son el trabajo real |
| **Escaneo de vulnerabilidades** | OpenVAS o Tenable Nessus Essentials | Ejecuta escaneos periódicos, documenta y corrige los hallazgos |
| **Laboratorio de ataque** | VLAN aislada con Metasploitable y DVWA para practicar ataques | La conciencia ofensiva forma mejores defensores |
| **Cortafuegos/IDS** | Suricata en OPNsense con reglas personalizadas | Escribir reglas es una habilidad diferencial |
| **Inteligencia de amenazas** | MISP u OpenCTI consumiendo fuentes públicas de amenazas | La integración de inteligencia de amenazas es una habilidad sénior que la mayoría de juniors no tiene |

## El sistema de documentación que te consigue el trabajo

La documentación de tu laboratorio doméstico importa tanto como el propio laboratorio. Un error habitual: construir un entorno complejo pero no dejar nada escrito. La documentación es lo que compartes en las entrevistas, citas en tu currículum y publicas para generar credibilidad.

Estructura tu documentación para incluir:

1. **Diagrama de arquitectura**: un diagrama de red o sistema que muestre cada componente, VLAN y conexión. Usa draw.io o Excalidraw, exporta como PNG y súbelo a GitHub.
2. **Inventario de servicios**: una tabla con cada servicio en ejecución, su propósito, su host y su estado actual.
3. **Runbooks**: procedimientos paso a paso para tareas habituales (restauración de copias, restablecimiento de contraseñas, renovación de certificados, alta de una nueva VM).
4. **Informes de incidente**: para cada fallo o mala configuración importante, escribe un breve análisis posterior: qué pasó, qué hiciste, qué aprendiste y qué cambiaste.
5. **Registro de cambios**: un registro continuo de los cambios importantes del entorno con fechas y justificación.

**Pon todo esto en un repositorio público de GitHub.** Enlázalo desde tu currículum y tu perfil de LinkedIn. Este es tu portafolio.

## Hardware para empezar

No necesitas hardware caro para construir un laboratorio doméstico útil. Un mínimo realista:

| Opción | Coste | Qué obtienes |
|---|---|---|
| **Una estación de trabajo Dell/HP SFF usada** | 100–200 $ | 16–32 GB de RAM, suficiente para 5–8 VM, Proxmox de un solo nodo |
| **Dos estaciones de trabajo SFF** | 200–400 $ | Mini clúster de Proxmox con práctica de migración en vivo |
| **Servidor empresarial usado (R730/R720)** | 150–400 $ | RAM ECC completa, RAID, IPMI, experiencia real de centro de datos |
| **Clúster de Raspberry Pi** | 150–300 $ | Laboratorio de Kubernetes sobre ARM, bajo consumo |
| **Switch gestionable** | 30–80 $ usado | Práctica de VLAN, puertos troncales, STP, conmutación real |

Los niveles gratuitos de cloud (AWS, Azure, GCP) complementan el hardware físico. Usa el nivel gratuito de AWS para todo lo que requiera servicios específicos de cloud. Reserva el laboratorio físico para el trabajo de red, AD y almacenamiento.

## Qué evitar

- **Nunca pongas copias de seguridad sin probar en un runbook.** Prueba cada procedimiento de restauración antes de escribirlo. Un runbook que dice "restaurar desde la copia" cuando la copia no se ha verificado es una responsabilidad.
- **No expongas servicios de tu red doméstica a internet** sin un proxy inverso, reglas de cortafuegos adecuadas y fail2ban o equivalente. La práctica de seguridad empieza en tu propio laboratorio.
- **No documentes solo el camino feliz.** A los entrevistadores les interesan los fallos y las recuperaciones. Documenta los incidentes con honestidad.

## Siguientes pasos

- [¿Es una buena carrera la de IT?](/it-career-playbook/getting-started-in-it/is-it-a-good-career/)
- [Recursos de formación en IT en línea](/it-career-playbook/getting-started-in-it/it-training-resources-online/)
- [Inicio del Manual de carrera en IT](/it-career-playbook-start/)
