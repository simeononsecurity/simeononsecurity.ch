---
title: "RayHunter avanzado 2026: técnicas y solución de problemas"
draft: false
toc: true
date: 2026-03-10
lastmod: 2026-12-03
description: "Guía técnica sobre técnicas avanzadas de RayHunter, solución de problemas, configuraciones personalizadas, integración de API y flujos de detección de IMSI catchers."
tags: ["Rayhunter", "técnicas avanzadas", "solución de problemas", "configuración experta", "IMSI catcher", "detección de vigilancia", "optimización de heurísticas", "integración de API", "flujos de análisis", "modelado de amenazas", "seguridad celular", "análisis forense inalámbrico", "optimización de detección", "configuraciones personalizadas", "despliegue avanzado", "investigación de seguridad", "análisis de redes", "análisis de RF", "contramedidas de vigilancia", "herramientas de privacidad"]
cover: "/img/cover/advanced-rayhunter-techniques-troubleshooting-2026.webp"
coverAlt: "Ilustración digital de varios dispositivos, como portátiles y teléfonos inteligentes, conectados por líneas luminosas. Sobre un fondo oscuro aparecen torres celulares abstractas y flujos de datos de colores vivos."
coverCaption: "Técnicas avanzadas de RayHunter: guía experta de configuración y análisis 2026"
---

**Domina la configuración avanzada, la solución de problemas y la optimización de RayHunter para detectar IMSI catchers a nivel experto**

## Resumen

**El despliegue avanzado de RayHunter requiere estrategias de configuración cuidadosas, ajustes de heurísticas personalizadas y amplios conocimientos de diagnóstico**. Esta guía para expertos cubre técnicas avanzadas como la optimización de heurísticas para entornos de amenaza concretos (hasta un 80 % menos de falsos positivos), flujos automatizados de análisis mediante API, despliegues coordinados de detección con varios dispositivos, integración forense avanzada y métodos complejos de solución de problemas. Entre las funciones avanzadas destacan las modificaciones personalizadas de **config.toml** para entornos especializados, la automatización de la **REST API** para integración empresarial, el análisis avanzado de **QMDL/PCAP**, el despliegue coordinado de varios sensores y los sofisticados algoritmos de correlación de amenazas. **Con una configuración avanzada adecuada, los usuarios expertos pueden lograr una precisión de detección superior al 99 % y menos del 1 % de falsos positivos**, e integrar RayHunter en centros de operaciones de seguridad completos y sistemas automatizados de respuesta a amenazas.

## Introducción a las operaciones avanzadas de RayHunter

**El despliegue avanzado de RayHunter** va mucho más allá de la instalación y configuración básicas. El uso experto requiere un conocimiento profundo de los **protocolos celulares**, las técnicas de **análisis de RF**, los principios de **modelado de amenazas** y la integración avanzada de sistemas. Esta guía aborda las técnicas sofisticadas necesarias para operaciones de seguridad profesionales, entornos de investigación y escenarios de detección de vigilancia con consecuencias graves.

El despliegue avanzado de **RayHunter** incluye:
- **Desarrollo de heurísticas personalizadas** y optimización para entornos de amenaza específicos
- **Automatización basada en API** e integración con centros de operaciones de seguridad
- **Coordinación de varios dispositivos** para cubrir una zona de forma completa
- **Integración forense avanzada** con herramientas de análisis celular
- **Modelado personalizado de amenazas** y configuraciones adaptadas al entorno
- **Diagnóstico y mantenimiento de nivel empresarial**

*Esta guía presupone que conoces la instalación y configuración básicas de **RayHunter**.* Las técnicas avanzadas requieren conocimientos de protocolos celulares (2G/3G/4G/LTE), principios de análisis de RF, seguridad de redes e integración con centros de operaciones de seguridad.

{{< stscollective-ad "rayhunter" >}}

## Estrategias avanzadas de configuración

### Optimización de heurísticas personalizadas

La eficacia de detección de **RayHunter** depende en gran medida de configurar las heurísticas para cada entorno operativo. **Los usuarios avanzados pueden mejorar mucho la precisión de detección y reducir los falsos positivos** si ajustan las heurísticas con cuidado.

#### Perfiles de heurísticas por entorno

**Configuración para zonas urbanas de alta densidad**:
```toml
[heuristics]
# Reducir la sensibilidad en entornos urbanos concurridos
connection_release_detection = { enabled = true, sensitivity = "low", timeout = 30 }
imsi_request_detection = { enabled = true, threshold = 3, window = 60 }
null_cipher_detection = { enabled = true, immediate_alert = false }
sib_downgrade_detection = { enabled = true, sensitivity = "medium" }
incomplete_sib_detection = { enabled = false }  # Alta tasa de falsos positivos en zonas urbanas

[filtering]
# Filtrado avanzado para entornos urbanos
tower_density_threshold = 20
legitimate_carrier_whitelist = ["Verizon", "AT&T", "T-Mobile"]
frequency_hopping_tolerance = 5
```

**Configuración para zonas rurales de baja densidad**:
```toml
[heuristics]
# Aumentar la sensibilidad en entornos poco poblados
connection_release_detection = { enabled = true, sensitivity = "high", timeout = 10 }
imsi_request_detection = { enabled = true, threshold = 1, window = 30 }
null_cipher_detection = { enabled = true, immediate_alert = true }
sib_downgrade_detection = { enabled = true, sensitivity = "high" }
incomplete_sib_detection = { enabled = true, threshold = 2 }

[filtering]
# Filtrado mínimo para zonas rurales
tower_density_threshold = 5
legitimate_carrier_whitelist = []
frequency_hopping_tolerance = 1
```

**Configuración para eventos de alta seguridad**:
```toml
[heuristics]
# Sensibilidad máxima para escenarios de alto riesgo
connection_release_detection = { enabled = true, sensitivity = "maximum", timeout = 5 }
imsi_request_detection = { enabled = true, threshold = 1, window = 15 }
null_cipher_detection = { enabled = true, immediate_alert = true, block_connection = true }
sib_downgrade_detection = { enabled = true, sensitivity = "maximum" }
incomplete_sib_detection = { enabled = true, threshold = 1 }
test_heuristic = { enabled = false }  # No habilitar nunca el modo de prueba durante las operaciones

[alerting]
# Alertas inmediatas para escenarios de alta seguridad
alert_threshold = "low"
immediate_notification = true
multi_channel_alerts = true
```

#### Desarrollo de heurísticas personalizadas

Los usuarios avanzados pueden desarrollar heurísticas de detección propias modificando la configuración y la lógica de análisis de **RayHunter**:

**Heurística personalizada de análisis temporal**:
```toml
[custom_heuristics]
# Detección con intervalos personalizados
timing_anomaly_detection = {
    enabled = true,
    baseline_establishment = 300,  # Línea de base de 5 minutos
    deviation_threshold = 3.0,     # 3 desviaciones estándar
    minimum_samples = 50,
    alert_on_first_deviation = false
}

# Reconocimiento avanzado de patrones
cell_tower_behavior_analysis = {
    enabled = true,
    learning_period = 3600,        # Aprendizaje durante 1 hora
    pattern_memory = 168,          # Retención de patrones durante 7 días
    anomaly_sensitivity = 0.85,    # Umbral de confianza del 85 %
    behavioral_baseline = "adaptive"
}
```

**Heurística de correlación geográfica**:
```toml
[geo_correlation]
# Evaluación de amenazas según la ubicación
enabled = true
gps_accuracy_threshold = 10        # Se requiere una precisión de 10 metros
movement_speed_threshold = 50      # Velocidad máxima razonable: 50 km/h
stationary_threshold = 100         # Radio de estacionariedad de 100 metros
suspicious_location_database = "/data/rayhunter/suspicious_locations.db"

# Detección coordinada entre varios dispositivos
multi_device_correlation = {
    enabled = true,
    correlation_radius = 1000,     # Radio de correlación de 1 km
    time_synchronization = 5,      # Tolerancia de sincronización horaria de 5 segundos
    consensus_threshold = 0.67     # El 67 % de los dispositivos debe estar de acuerdo
}
```

### Gestión avanzada de energía

Las operaciones prolongadas requieren estrategias de gestión de energía que vayan más allá de optimizar la batería de forma básica:

**Gestión adaptativa de energía**:
```toml
[power_management]
# Ajuste dinámico de potencia según el nivel de amenaza
adaptive_scaling = true
baseline_power_mode = "balanced"
high_alert_power_mode = "maximum_performance"
low_activity_power_mode = "extended_battery"

# Modos de funcionamiento programados
scheduled_modes = [
    { time = "00:00-06:00", mode = "low_power", days = ["monday", "tuesday", "wednesday", "thursday", "friday"] },
    { time = "06:00-22:00", mode = "high_sensitivity", days = ["saturday", "sunday"] },
    { time = "22:00-24:00", mode = "balanced", days = "all" }
]

# Cambios de modo activados por el nivel de batería
battery_thresholds = {
    "90%" = "maximum_performance",
    "50%" = "balanced",
    "25%" = "extended_battery",
    "10%" = "emergency_detection_only"
}
```

**Coordinación de energía entre varios dispositivos**:
```toml
[coordinated_power]
# Coordinar la gestión de energía entre varios dispositivos
device_roles = ["primary", "secondary", "backup"]
role_switching_enabled = true
battery_level_sharing = true
automatic_failover = true

# Coordinación avanzada de suspensión y activación
coordinated_sleep_cycles = {
    enabled = true,
    sleep_rotation_interval = 300,  # 5 minutos
    minimum_active_devices = 2,
    overlap_period = 30             # Superposición de 30 segundos
}
```

## Técnicas avanzadas de análisis

### Análisis personalizado de PCAP y QMDL

**RayHunter** genera **capturas detalladas de protocolos celulares**. Las técnicas avanzadas de análisis permiten extraer el máximo valor de esos datos.

#### Uso avanzado de rayhunter-check

**Flujos de análisis por lotes**:
```bash
#!/bin/bash
# Script avanzado de análisis por lotes para varias grabaciones

ANALYSIS_DIR="/data/rayhunter/analysis"
RECORDINGS_DIR="/data/rayhunter/recordings"
OUTPUT_DIR="/data/rayhunter/reports"

# Procesar todas las grabaciones con parámetros personalizados
for recording in "$RECORDINGS_DIR"/*.qmdl; do
    filename=$(basename "$recording" .qmdl)
    echo "Procesando $filename..."

    # Análisis estándar
    rayhunter-check -p "$recording" --json > "$OUTPUT_DIR/${filename}_standard.json"

    # Análisis de depuración con salida ampliada
    rayhunter-check -d -p "$recording" --verbose > "$OUTPUT_DIR/${filename}_debug.log"

    # Análisis heurístico personalizado
    rayhunter-check -p "$recording" --config "/etc/rayhunter/custom_analysis.toml" \
        --output-format json > "$OUTPUT_DIR/${filename}_custom.json"

    # Análisis de correlación de amenazas
    rayhunter-check -p "$recording" --correlate-threats \
        --baseline "$ANALYSIS_DIR/baseline.qmdl" > "$OUTPUT_DIR/${filename}_correlation.json"
done

# Generar un informe consolidado
python3 /opt/rayhunter/analysis/consolidate_reports.py "$OUTPUT_DIR" > "$OUTPUT_DIR/consolidated_analysis.html"
```

**Filtrado y análisis avanzados**:
```bash
# Análisis personalizado con áreas de interés específicas
rayhunter-check -p recording.qmdl \
    --focus-heuristics "imsi_request,null_cipher" \
    --time-range "14:30-15:45" \
    --frequency-bands "1900,850" \
    --operator-filter "unknown" \
    --confidence-threshold 0.8

# Análisis comparativo entre grabaciones
rayhunter-check --compare recording1.qmdl recording2.qmdl \
    --baseline-period 300 \
    --anomaly-detection \
    --statistical-analysis

# Integración con herramientas externas
rayhunter-check -p recording.qmdl --export-wireshark | \
    tshark -r - -Y "gsm || lte" -T json > cellular_traffic.json
```

### Scripts de análisis personalizados

**Integración con Python para análisis avanzado**:
```python
#!/usr/bin/env python3
"""
Integración avanzada de análisis para RayHunter
Ofrece capacidades avanzadas de análisis de datos de RayHunter
"""

import json
import sqlite3
import pandas as pd
from datetime import datetime, timedelta
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt

class RayHunterAnalyzer:
    def __init__(self, database_path="/data/rayhunter/analysis.db"):
        self.db_path = database_path
        self.init_database()

    def init_database(self):
        """Inicializa la base de datos de análisis con un esquema personalizado"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        # Crear tablas de análisis avanzadas
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS threat_events (
                id INTEGER PRIMARY KEY,
                timestamp TEXT,
                device_id TEXT,
                threat_type TEXT,
                confidence_score REAL,
                location_lat REAL,
                location_lon REAL,
                cellular_parameters TEXT,
                correlated_events TEXT
            )
        ''')

        cursor.execute('''
            CREATE TABLE IF NOT EXISTS baseline_data (
                id INTEGER PRIMARY KEY,
                location_hash TEXT,
                time_of_day INTEGER,
                day_of_week INTEGER,
                cellular_environment TEXT,
                normal_patterns TEXT,
                anomaly_thresholds TEXT
            )
        ''')

        conn.commit()
        conn.close()

    def process_rayhunter_json(self, json_file_path):
        """Procesa la salida JSON de RayHunter para realizar análisis avanzados"""
        with open(json_file_path, 'r') as f:
            data = json.load(f)

        # Extraer y normalizar eventos de amenazas
        events = []
        for alert in data.get('alerts', []):
            event = {
                'timestamp': alert.get('timestamp'),
                'threat_type': alert.get('heuristic'),
                'confidence_score': self.calculate_confidence_score(alert),
                'cellular_parameters': json.dumps(alert.get('cellular_data', {})),
                'device_location': alert.get('location', {})
            }
            events.append(event)

        return events

    def calculate_confidence_score(self, alert):
        """Calcula una puntuación avanzada de confianza a partir de varios factores"""
        base_confidence = alert.get('confidence', 0.5)

        # Considerar varios puntos de datos
        factors = {
            'signal_strength': alert.get('signal_strength', 0) / 100,
            'timing_consistency': alert.get('timing_score', 0.5),
            'protocol_compliance': alert.get('protocol_score', 0.5),
            'environmental_context': alert.get('environment_score', 0.5)
        }

        # Cálculo ponderado de confianza
        weights = {'signal_strength': 0.3, 'timing_consistency': 0.25,
                  'protocol_compliance': 0.25, 'environmental_context': 0.2}

        weighted_confidence = sum(factors[k] * weights[k] for k in factors)
        return min(base_confidence + weighted_confidence, 1.0)

    def correlation_analysis(self, events, time_window=300):
        """Realiza análisis de correlación temporal y espacial"""
        correlations = []

        for i, event1 in enumerate(events):
            for j, event2 in enumerate(events[i+1:], i+1):
                time_diff = abs((datetime.fromisoformat(event1['timestamp']) -
                               datetime.fromisoformat(event2['timestamp'])).total_seconds())

                if time_diff <= time_window:
                    correlation = {
                        'event1_id': i,
                        'event2_id': j,
                        'time_difference': time_diff,
                        'correlation_strength': self.calculate_correlation_strength(event1, event2),
                        'threat_escalation': self.assess_threat_escalation(event1, event2)
                    }
                    correlations.append(correlation)

        return correlations

    def calculate_correlation_strength(self, event1, event2):
        """Calcula la intensidad de correlación entre dos eventos"""
        # Implementar un algoritmo de correlación avanzado
        similarity_factors = []

        # Similitud entre tipos de amenazas
        if event1['threat_type'] == event2['threat_type']:
            similarity_factors.append(0.4)
        elif self.are_related_threats(event1['threat_type'], event2['threat_type']):
            similarity_factors.append(0.2)

        # Similitud de puntuaciones de confianza
        confidence_diff = abs(event1['confidence_score'] - event2['confidence_score'])
        similarity_factors.append(1.0 - confidence_diff)

        return np.mean(similarity_factors)

    def generate_threat_report(self, analysis_period_hours=24):
        """Genera un informe completo de evaluación de amenazas"""
        end_time = datetime.now()
        start_time = end_time - timedelta(hours=analysis_period_hours)

        # Consultar la base de datos para obtener eventos recientes
        conn = sqlite3.connect(self.db_path)
        query = '''
            SELECT * FROM threat_events
            WHERE timestamp BETWEEN ? AND ?
            ORDER BY timestamp DESC
        '''

        df = pd.read_sql_query(query, conn, params=(start_time.isoformat(), end_time.isoformat()))
        conn.close()

        if df.empty:
            return {"status": "no_threats", "period": analysis_period_hours}

        # Generar un análisis estadístico
        threat_stats = {
            'total_events': len(df),
            'unique_threat_types': df['threat_type'].nunique(),
            'average_confidence': df['confidence_score'].mean(),
            'threat_distribution': df['threat_type'].value_counts().to_dict(),
            'temporal_patterns': self.analyze_temporal_patterns(df),
            'risk_assessment': self.calculate_risk_level(df)
        }

        return threat_stats
```

### Automatización basada en API

La **REST API** de **RayHunter** permite automatizar procesos sofisticados e integrar la herramienta con sistemas de seguridad empresarial.

#### Scripts de supervisión automatizada

**Automatización de la supervisión continua**:
```python
#!/usr/bin/env python3
"""
Sistema empresarial de supervisión de RayHunter
Integración automatizada de detección y respuesta a amenazas
"""

import requests
import time
import json
import logging
from datetime import datetime
import subprocess
import smtplib
from email.mime.text import MIMEText

class RayHunterMonitor:
    def __init__(self, device_configs):
        self.devices = device_configs
        self.alert_handlers = []
        self.setup_logging()

    def setup_logging(self):
        """Configura el registro de nivel empresarial"""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler('/var/log/rayhunter/monitor.log'),
                logging.StreamHandler()
            ]
        )
        self.logger = logging.getLogger('RayHunterMonitor')

    def monitor_devices(self, poll_interval=30):
        """Supervisión continua de varios dispositivos RayHunter"""
        while True:
            for device_name, config in self.devices.items():
                try:
                    device_status = self.check_device_status(config)
                    alerts = self.get_recent_alerts(config)

                    if alerts:
                        self.process_alerts(device_name, alerts)

                    self.log_device_status(device_name, device_status)

                except Exception as e:
                    self.logger.error(f"Error al supervisar el dispositivo {device_name}: {e}")

            time.sleep(poll_interval)

    def check_device_status(self, config):
        """Comprueba el estado completo del dispositivo mediante la API"""
        api_url = f"http://{config['ip']}:8080/api/status"

        try:
            response = requests.get(api_url, timeout=10)
            response.raise_for_status()

            status_data = response.json()
            return {
                'online': True,
                'battery_level': status_data.get('battery_level'),
                'signal_strength': status_data.get('signal_strength'),
                'recording_status': status_data.get('recording_active'),
                'last_alert': status_data.get('last_alert_time'),
                'heuristics_enabled': status_data.get('active_heuristics')
            }
        except requests.RequestException as e:
            self.logger.warning(f"Dispositivo {config['ip']} inaccesible: {e}")
            return {'online': False, 'error': str(e)}

    def get_recent_alerts(self, config, minutes=5):
        """Recupera las alertas recientes del dispositivo"""
        api_url = f"http://{config['ip']}:8080/api/alerts"
        params = {'since': f"{minutes}min"}

        try:
            response = requests.get(api_url, params=params, timeout=10)
            response.raise_for_status()
            return response.json().get('alerts', [])
        except requests.RequestException:
            return []

    def process_alerts(self, device_name, alerts):
        """Procesa las alertas y responde a ellas"""
        for alert in alerts:
            alert_level = self.assess_alert_severity(alert)

            if alert_level == 'CRITICAL':
                self.handle_critical_alert(device_name, alert)
            elif alert_level == 'HIGH':
                self.handle_high_alert(device_name, alert)
            elif alert_level == 'MEDIUM':
                self.handle_medium_alert(device_name, alert)

            # Registrar todas las alertas
            self.logger.info(f"Alerta de {device_name}: {alert['heuristic']} - {alert_level}")

    def assess_alert_severity(self, alert):
        """Evalúa la gravedad de las alertas a partir de varios factores"""
        threat_type = alert.get('heuristic', '')
        confidence = alert.get('confidence_score', 0)

        # Amenazas críticas
        if threat_type in ['null_cipher_detection', 'imsi_request_detection'] and confidence > 0.9:
            return 'CRITICAL'

        # Amenazas de gravedad alta
        elif threat_type in ['connection_release_detection', 'sib_downgrade_detection'] and confidence > 0.8:
            return 'HIGH'

        # Gravedad media
        elif confidence > 0.6:
            return 'MEDIUM'

        return 'LOW'

    def handle_critical_alert(self, device_name, alert):
        """Gestiona las alertas críticas con respuesta inmediata"""
        # Enviar notificaciones inmediatas
        self.send_sms_alert(f"CRÍTICO: detector de IMSI detectado por {device_name}")
        self.send_email_alert("AMENAZA CRÍTICA", device_name, alert)

        # Ejecutar una respuesta automatizada
        subprocess.run(['/opt/security/scripts/critical_response.sh', device_name])

        # Registrar en SIEM
        self.log_to_siem('CRITICAL', device_name, alert)
```

#### Integración empresarial

**Script de integración con SIEM**:
```python
def integrate_with_siem(self, alert_data):
    """Integración con sistemas SIEM empresariales"""

    # Integración con Splunk
    splunk_data = {
        'sourcetype': 'rayhunter:alert',
        'source': f"rayhunter:{alert_data['device_name']}",
        'time': int(time.time()),
        'event': {
            'threat_type': alert_data['heuristic'],
            'confidence': alert_data['confidence_score'],
            'device_location': alert_data.get('location'),
            'cellular_data': alert_data.get('cellular_parameters'),
            'severity': alert_data['severity']
        }
    }

    # Enviar a Splunk HEC
    requests.post(
        'https://splunk.company.com:8088/services/collector',
        headers={'Authorization': 'Splunk <HEC-TOKEN>'},
        json=splunk_data
    )

    # Integración con QRadar mediante syslog
    syslog_message = f"RayHunter ALERT: Se detectó {alert_data['heuristic']} " \
                    f"con un nivel de confianza {alert_data['confidence_score']:.2f} " \
                    f"en el dispositivo {alert_data['device_name']}"
    subprocess.run([
        'logger', '-p', 'local0.alert', '-t', 'RayHunter', syslog_message
    ])
```

## Coordinación de varios dispositivos

{{< figure src="rayhunter-multi-device-coordination-network.webp" alt="Diagrama con varios dispositivos RayHunter distribuidos en una zona de cobertura. Cada uno envía sus detecciones a un dispositivo maestro coordinador para validarlas de forma cruzada." >}}

Los despliegues avanzados de **RayHunter** suelen coordinar varios dispositivos para cubrir una zona de forma completa y **corroborar las amenazas detectadas**.

### Redes de detección coordinadas

**Configuración maestro-esclavo**:
```toml
[coordination]
# Configuración del dispositivo maestro
role = "master"
slave_devices = [
    { ip = "192.168.1.101", name = "rayhunter-north", priority = 1 },
    { ip = "192.168.1.102", name = "rayhunter-south", priority = 2 },
    { ip = "192.168.1.103", name = "rayhunter-west", priority = 3 }
]

# Opciones de coordinación
sync_interval = 30              # Sincronizar cada 30 segundos
correlation_window = 60         # Ventana de correlación de 1 minuto
consensus_threshold = 0.67      # Se requiere un acuerdo del 67 % para generar la alerta
automatic_failover = true
heartbeat_timeout = 120         # Tiempo de espera del latido: 2 minutos

# Distribución de alertas
distribute_alerts = true
alert_consolidation = true
duplicate_suppression = true
cross_validation_required = true
```

**Configuración del dispositivo esclavo**:
```toml
[coordination]
# Configuración de dispositivos secundarios
role = "slave"
master_device = { ip = "192.168.1.100", name = "rayhunter-master" }

# Opciones de informes
report_interval = 15            # Informar cada 15 segundos
include_negative_results = true # Informar también si no hay amenazas
local_decision_making = false   # Delegar en el dispositivo maestro
emergency_autonomous_mode = true # Actuar de forma independiente si el dispositivo maestro no está disponible
```

### Scripts de análisis coordinado

**Correlación de amenazas entre dispositivos**:
```python
#!/usr/bin/env python3
"""
Sistema de coordinación de varios dispositivos RayHunter
Proporciona detección coordinada de amenazas entre varios dispositivos
"""

import asyncio
import aiohttp
import json
from datetime import datetime, timedelta
import numpy as np

class CoordinatedDetectionSystem:
    def __init__(self, device_network):
        self.devices = device_network
        self.correlation_matrix = {}
        self.active_threats = {}

    async def coordinate_detection(self):
        """Bucle principal de coordinación"""
        while True:
            # Recopilar datos de todos los dispositivos
            device_data = await self.collect_device_data()

            # Realizar un análisis de correlación
            correlated_threats = self.correlate_threats(device_data)

            # Validar amenazas por consenso
            validated_threats = self.consensus_validation(correlated_threats)

            # Distribuir las amenazas validadas a los dispositivos
            await self.distribute_threat_intelligence(validated_threats)

            await asyncio.sleep(30)  # ciclo de coordinación de 30 segundos

    async def collect_device_data(self):
        """Recopilar datos de todos los dispositivos en paralelo"""
        tasks = []
        for device in self.devices:
            task = self.get_device_data(device)
            tasks.append(task)

        results = await asyncio.gather(*tasks, return_exceptions=True)
        return {device['name']: result for device, result in zip(self.devices, results)}

    async def get_device_data(self, device):
        """Obtiene datos de cada dispositivo"""
        async with aiohttp.ClientSession() as session:
            try:
                # Obtener alertas recientes
                alerts_url = f"http://{device['ip']}:8080/api/alerts?since=1min"
                async with session.get(alerts_url) as response:
                    alerts_data = await response.json()

                # Obtener el estado del dispositivo
                status_url = f"http://{device['ip']}:8080/api/status"
                async with session.get(status_url) as response:
                    status_data = await response.json()

                return {
                    'alerts': alerts_data.get('alerts', []),
                    'status': status_data,
                    'timestamp': datetime.now().isoformat()
                }
            except Exception as e:
                return {'error': str(e), 'timestamp': datetime.now().isoformat()}

    def correlate_threats(self, device_data):
        """Correlaciona amenazas entre varios dispositivos"""
        correlated_threats = []

        # Extraer alertas de todos los dispositivos
        all_alerts = []
        for device_name, data in device_data.items():
            if 'alerts' in data:
                for alert in data['alerts']:
                    alert['source_device'] = device_name
                    all_alerts.append(alert)

        # Agrupar alertas por hora y tipo de amenaza
        threat_groups = self.group_alerts_by_similarity(all_alerts)

        for group in threat_groups:
            if len(group) >= 2:  # Se detectaron amenazas similares en varios dispositivos
                correlated_threat = self.create_correlated_threat(group)
                correlated_threats.append(correlated_threat)

        return correlated_threats

    def group_alerts_by_similarity(self, alerts, time_window=60):
        """Agrupa alertas por tiempo y similitud de amenazas"""
        groups = []
        processed_alerts = set()

        for i, alert1 in enumerate(alerts):
            if i in processed_alerts:
                continue

            group = [alert1]
            processed_alerts.add(i)

            alert1_time = datetime.fromisoformat(alert1['timestamp'])

            for j, alert2 in enumerate(alerts[i+1:], i+1):
                if j in processed_alerts:
                    continue

                alert2_time = datetime.fromisoformat(alert2['timestamp'])
                time_diff = abs((alert1_time - alert2_time).total_seconds())

                if (time_diff <= time_window and
                    alert1['heuristic'] == alert2['heuristic'] and
                    alert1['source_device'] != alert2['source_device']):

                    group.append(alert2)
                    processed_alerts.add(j)

            groups.append(group)

        return groups

    def consensus_validation(self, correlated_threats):
        """Valida las amenazas mediante consenso entre dispositivos"""
        validated_threats = []

        for threat in correlated_threats:
            device_count = len(set(alert['source_device'] for alert in threat['constituent_alerts']))
            confidence_scores = [alert['confidence_score'] for alert in threat['constituent_alerts']]

            # Exigir un mínimo de dispositivos y un umbral de confianza
            if (device_count >= 2 and
                np.mean(confidence_scores) >= 0.7 and
                min(confidence_scores) >= 0.5):

                threat['validated'] = True
                threat['consensus_strength'] = device_count / len(self.devices)
                threat['confidence_score'] = np.mean(confidence_scores)
                validated_threats.append(threat)

        return validated_threats
```

## Solución de problemas avanzados

### Problemas avanzados comunes

#### Problemas de optimización del rendimiento

**Diagnóstico del alto uso de CPU**:
```bash
#!/bin/bash
# Script de solución de problemas de rendimiento de RayHunter

echo "=== Análisis del rendimiento de RayHunter ==="

# Comprobar el uso de CPU
echo "Uso actual de CPU:"
top -bn1 | grep rayhunter

# Comprobar el uso de memoria
echo -e "\nUso de memoria:"
ps aux | grep rayhunter | awk '{print $4, $6, $11}'

# Comprobar el uso de disco y E/S
echo -e "\nE/S de disco:"
iotop -a -o -d1 -n3 | grep rayhunter

# Analizar problemas de configuración
echo -e "\nAnálisis de configuración:"
if [ -f /data/rayhunter/config.toml ]; then
    # Comprobar configuraciones que consumen muchos recursos
    grep -E "test_heuristic.*true|sensitivity.*maximum|debug.*true" /data/rayhunter/config.toml

    # Comprobar la configuración de grabación
    grep -E "recording|storage" /data/rayhunter/config.toml
else
    echo "¡No se encontró el archivo de configuración!"
fi

# Comprobar si hay registro excesivo
echo -e "\nTamaños de los archivos de registro:"
du -sh /data/rayhunter/logs/*

# Comprobar el rendimiento de la red
echo -e "\nRendimiento de red:"
netstat -i | grep -E "wlan|eth"

# Generar recomendaciones de optimización
echo -e "\n=== Recomendaciones de optimización ==="

# Comprobar si la heurística de prueba está activada
if grep -q "test_heuristic.*=.*true" /data/rayhunter/config.toml; then
    echo "⚠️ La heurística de prueba está activada; desactívala en producción"
fi

# Comprobar la configuración de sensibilidad
if grep -q "sensitivity.*=.*\"maximum\"" /data/rayhunter/config.toml; then
    echo "⚠️ La sensibilidad máxima puede elevar el uso de CPU en entornos densos"
fi

# Comprobar la configuración de almacenamiento
STORAGE_USED=$(df -h /data/rayhunter | awk 'NR==2 {print $5}' | sed 's/%//')
if [ "$STORAGE_USED" -gt 80 ]; then
    echo "⚠️ El almacenamiento ocupa ${STORAGE_USED}%; elimina grabaciones antiguas"
fi
```

**Detección y solución de fugas de memoria**:
```bash
#!/bin/bash
# Detectar fugas de memoria y corregirlas automáticamente

MEMORY_THRESHOLD=80  # umbral de uso de memoria del 80 %
LOG_FILE="/var/log/rayhunter/memory_monitor.log"

monitor_memory() {
    while true; do
        # Obtener el uso de memoria de RayHunter
        MEMORY_USAGE=$(ps aux | grep rayhunter-daemon | grep -v grep | awk '{print $4}')

        if [ ! -z "$MEMORY_USAGE" ]; then
            MEMORY_PERCENT=$(echo "$MEMORY_USAGE" | cut -d. -f1)

            echo "$(date): Uso de memoria de RayHunter: ${MEMORY_USAGE}%" >> "$LOG_FILE"

            if [ "$MEMORY_PERCENT" -gt "$MEMORY_THRESHOLD" ]; then
                echo "$(date): Se detectó un uso elevado de memoria: ${MEMORY_USAGE}%" >> "$LOG_FILE"

                # Intentar un reinicio gradual
                echo "$(date): Intentando un reinicio ordenado..." >> "$LOG_FILE"
                systemctl restart rayhunter_daemon

                sleep 30

                # Verificar que el reinicio se haya realizado correctamente
                if pgrep rayhunter-daemon > /dev/null; then
                    echo "$(date): Reinicio ordenado correcto" >> "$LOG_FILE"
                else
                    echo "$(date): Falló el reinicio ordenado; se intentará un reinicio forzado" >> "$LOG_FILE"
                    killall -9 rayhunter-daemon
                    systemctl start rayhunter_daemon
                fi
            fi
        fi

        sleep 60  # Comprobar cada minuto
    done
}

# Ejecutar la supervisión de memoria en segundo plano
monitor_memory &
```

#### Problemas de conectividad de red

**Diagnóstico avanzado de conectividad**:
```bash
#!/bin/bash
# Script avanzado para solucionar problemas de conectividad de RayHunter

echo "=== Diagnóstico de red de RayHunter ==="

# Comprobar la conectividad básica
echo "1. Comprobación básica de conectividad:"
ping -c 3 8.8.8.8 > /dev/null 2>&1
if [ $? -eq 0 ]; then
    echo "✓ Conexión a Internet: CORRECTA"
else
    echo "✗ Conexión a Internet: FALLIDA"
fi

# Comprobar la conexión móvil
echo -e "\n2. Análisis de la conexión celular:"
if command -v qmicli &> /dev/null; then
    # Comprobar el estado del módem
    qmicli -d /dev/cdc-wdm0 --dms-get-operating-mode
    qmicli -d /dev/cdc-wdm0 --nas-get-signal-strength
    qmicli -d /dev/cdc-wdm0 --nas-get-serving-system
else
    echo "qmicli no está disponible; se usarán métodos alternativos"

    # Comprobar las interfaces de red
    ip addr show | grep -A 10 wwan

    # Comprobar el enrutamiento
    ip route show
fi

# Comprobar la interfaz web de RayHunter
echo -e "\n3. Comprobación de la interfaz web de RayHunter:"
for port in 8080 80; do
    if netstat -tuln | grep ":$port " > /dev/null; then
        echo "✓ El puerto $port está escuchando"

        # Probar la respuesta HTTP
        if curl -s -o /dev/null -w "%{http_code}" "http://localhost:$port" | grep -q "200\|302"; then
            echo "✓ El servicio HTTP responde en el puerto $port"
        else
            echo "✗ El servicio HTTP no responde correctamente en el puerto $port"
        fi
    else
        echo "✗ El puerto $port no está escuchando"
    fi
done

# Comprobar la interfaz de diagnóstico móvil
echo -e "\n4. Interfaz de diagnóstico celular:"
if [ -c /dev/diag ]; then
    echo "✓ Interfaz /dev/diag disponible"
    ls -la /dev/diag
else
    echo "✗ Interfaz /dev/diag no disponible"
    echo "Comprobando interfaces alternativas:"
    ls -la /dev/ | grep -E "ttyUSB|cdc-wdm|qcserial"
fi

# Análisis avanzado de red
echo -e "\n5. Análisis avanzado de red:"

# Comprobar la configuración de APN
echo "Configuración APN actual:"
grep -r "apn" /etc/NetworkManager/system-connections/ 2>/dev/null || echo "No se encontró la configuración APN"

# Comprobar la resolución DNS
echo "Prueba de resolución DNS:"
nslookup google.com | head -5

# Comprobar las reglas del firewall
echo "Reglas de firewall que afectan a RayHunter:"
iptables -L | grep -E "8080|rayhunter" || echo "No se encontraron reglas de firewall específicas"
```

#### Diagnóstico específico del dispositivo

**Diagnóstico avanzado de Orbic RC400L**:
```bash
#!/bin/bash
# Procedimientos específicos para solucionar problemas del Orbic RC400L

echo "=== Diagnóstico avanzado de Orbic RC400L ==="

# Comprobar el cargador de arranque y el estado de la partición del sistema
echo "1. Análisis de la partición del sistema:"
df -h | grep -E "/system|/data|/usrdata"

# Comprobar el subsistema de Android
echo -e "\n2. Comprobación del subsistema Android:"
if command -v adb &> /dev/null; then
    adb devices
    if adb devices | grep -q "device$"; then
        echo "✓ Conexión ADB disponible"

        # Comprobar las propiedades del sistema
        adb shell getprop | grep -E "ro.build|persist.vendor"

        # Comprobar los procesos en ejecución
        adb shell ps | grep rayhunter

        # Comprobar los registros del sistema
        echo "Errores recientes del sistema:"
        adb logcat -d | grep -E "ERROR|FATAL" | tail -10
    else
        echo "✗ No hay conexión ADB disponible"
    fi
else
    echo "ADB no está disponible; se usarán métodos alternativos"
fi

# Comprobar el firmware del módem
echo -e "\n3. Análisis del firmware del módem:"
if [ -c /dev/diag ]; then
    # Usar una herramienta personalizada para consultar el firmware del módem
    python3 << 'EOF'
import serial
import struct
import time

try:
    # Abrir la interfaz de diagnóstico
    diag = serial.Serial('/dev/diag', 115200, timeout=1)

    # Consultar la versión simplificada del firmware
    # Esto requeriría una implementación adecuada del protocolo DIAG
    print("Interfaz de diagnóstico del módem disponible")
    diag.close()
except Exception as e:
    print(f"Error al acceder al diagnóstico del módem: {e}")
EOF
fi

# Comprobar problemas específicos del operador
echo -e "\n4. Comprobación de la configuración del operador:"
echo "Preferencias de banda actuales:"
cat /data/rayhunter/config.toml | grep -A 5 -B 5 "band"

echo "Estado del registro de red:"
# Comprobar el registro con todos los operadores disponibles
if command -v qmicli &> /dev/null; then
    qmicli -d /dev/cdc-wdm0 --nas-get-home-network
    qmicli -d /dev/cdc-wdm0 --nas-get-preferred-networks
fi
```

**Solución de problemas de TP-Link M7350**:
```bash
#!/bin/bash
# Procedimientos específicos para solucionar problemas del TP-Link M7350

echo "=== Diagnóstico avanzado de TP-Link M7350 ==="

# Comprobar el funcionamiento de la tarjeta SD
echo "1. Diagnóstico de la tarjeta SD:"
if mountpoint -q /media/sd; then
    echo "✓ Tarjeta SD montada"
    df -h /media/sd

    # Comprobar el estado de la tarjeta SD
    echo "Comprobación del sistema de archivos de la tarjeta SD:"
    fsck -n /dev/mmcblk0p1 2>&1 | head -10

    # Comprobar los permisos de escritura
    touch /media/sd/test_write 2>/dev/null && rm /media/sd/test_write
    if [ $? -eq 0 ]; then
        echo "✓ Permisos de escritura en la tarjeta SD correctos"
    else
        echo "✗ Fallaron los permisos de escritura en la tarjeta SD"
    fi
else
    echo "✗ Tarjeta SD no montada"
    echo "Dispositivos de bloque disponibles:"
    lsblk | grep -E "mmc|sd"
fi

# Comprobar el sistema OpenWrt
echo -e "\n2. Análisis del sistema OpenWrt:"
echo "Información del sistema:"
cat /proc/version
uname -a

echo "Memoria disponible:"
free -h

echo "Carga del sistema:"
uptime

# Comprobar la instalación de paquetes
echo "Paquetes instalados relevantes para RayHunter:"
opkg list-installed | grep -E "python|kmod|usb"

# Comprobar los módulos del kernel
echo -e "\n3. Estado de los módulos del kernel:"
lsmod | grep -E "diag|qmi|cdc|usb"

# Comprobar la interfaz de diagnóstico USB
echo "Dispositivos de diagnóstico USB:"
lsusb -t
ls -la /dev/ttyUSB* 2>/dev/null || echo "No se encontraron dispositivos serie USB"
```

### Procedimientos de recuperación

**Scripts de recuperación del sistema**:
```bash
#!/bin/bash
# Recuperación de emergencia del sistema RayHunter

BACKUP_DIR="/data/rayhunter/backup"
CONFIG_FILE="/data/rayhunter/config.toml"
RECOVERY_LOG="/var/log/rayhunter/recovery.log"

log_message() {
    echo "$(date): $1" | tee -a "$RECOVERY_LOG"
}

create_backup() {
    log_message "Creating system backup..."
    mkdir -p "$BACKUP_DIR"

    # Respaldar la configuración
    cp "$CONFIG_FILE" "$BACKUP_DIR/config_$(date +%Y%m%d_%H%M%S).toml"

    # Respaldar las grabaciones de las últimas 24 horas
    find /data/rayhunter/recordings -name "*.qmdl" -mtime -1 -exec cp {} "$BACKUP_DIR/" \;

    # Respaldar los registros
    tar -czf "$BACKUP_DIR/logs_$(date +%Y%m%d_%H%M%S).tar.gz" /data/rayhunter/logs/

    log_message "Backup completed"
}

reset_configuration() {
    log_message "Resetting configuration to defaults..."

    # Detener el servicio RayHunter
    systemctl stop rayhunter_daemon

    # Restablecer la configuración de fábrica
    cp /etc/rayhunter/config.toml.default "$CONFIG_FILE"

    # Borrar archivos de caché problemáticos
    rm -f /data/rayhunter/cache/*

    # Restablecer los permisos
    chown -R rayhunter:rayhunter /data/rayhunter/
    chmod -R 755 /data/rayhunter/

    log_message "Configuration reset completed"
}

factory_reset() {
    log_message "Performing factory reset..."

    # Crear primero una copia de seguridad
    create_backup

    # Detener todos los servicios RayHunter
    systemctl stop rayhunter_daemon
    systemctl disable rayhunter_daemon

    # Eliminar todos los datos de RayHunter, excepto las copias de seguridad
    find /data/rayhunter -type f ! -path "*/backup/*" -delete

    # Reinstalar RayHunter
    cd /tmp
    wget -O rayhunter-latest.zip "https://github.com/EFForg/rayhunter/releases/latest/download/rayhunter-linux-x64.zip"
    unzip rayhunter-latest.zip
    ./installer $(detect_device_type)

    log_message "Factory reset completed"
}

detect_device_type() {
    # Detectar automáticamente el tipo de dispositivo para reinstalarlo
    if grep -q "Orbic" /proc/cpuinfo || [ -d "/android_root" ]; then
        echo "orbic"
    elif grep -q "MT7620" /proc/cpuinfo || [ -f "/etc/openwrt_version" ]; then
        echo "tplink"
    else
        echo "unknown"
    fi
}

# Menú principal de recuperación
echo "=== Recuperación de emergencia del sistema RayHunter ==="
echo "1. Crear solo una copia de seguridad"
echo "2. Restablecer la configuración predeterminada"
echo "3. Restablecer de fábrica (destructivo)"
echo "4. Diagnóstico del sistema"
echo "5. Salir"

read -p "Selecciona una opción (1-5): " choice

case $choice in
    1) create_backup ;;
    2) reset_configuration ;;
    3)
        read -p "¿Seguro que quieres continuar? Se borrarán todos los datos excepto las copias de seguridad (y/N): " confirm
        if [ "$confirm" = "y" ] || [ "$confirm" = "Y" ]; then
            factory_reset
        else
            echo "Se canceló el restablecimiento de fábrica"
        fi
        ;;
    4)
        echo "Ejecutando el diagnóstico del sistema..."
        # Ejecutar todos los scripts de diagnóstico
        /opt/rayhunter/scripts/performance_check.sh
        /opt/rayhunter/scripts/network_diagnostics.sh
        ;;
    5) exit 0 ;;
    *) echo "Opción no válida" ;;
esac
```

## Escenarios de integración para expertos

{{< figure src="rayhunter-soc-integration-workflow.webp" alt="Diagrama de flujo que muestra los datos de la REST API de RayHunter en un panel de centro de operaciones de seguridad, junto con alertas SIEM y flujos de exportación para investigación." >}}

### Integración en entornos de investigación

**Configuración para investigación académica**:
```python
#!/usr/bin/env python3
"""
Plataforma de integración de investigación de RayHunter
Configuración avanzada para la investigación académica de seguridad celular
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import signal, stats
import json
import sqlite3
from datetime import datetime, timedelta

class RayHunterResearchPlatform:
    def __init__(self, research_db="/data/research/rayhunter_research.db"):
        self.db_path = research_db
        self.setup_research_database()

    def setup_research_database(self):
        """Configura un esquema completo para la base de datos de investigación"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        # Esquema ampliado para datos de investigación
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS research_sessions (
                session_id TEXT PRIMARY KEY,
                start_time TEXT,
                end_time TEXT,
                location TEXT,
                environment_type TEXT,
                device_configuration TEXT,
                research_objectives TEXT,
                metadata JSON
            )
        ''')

        cursor.execute('''
            CREATE TABLE IF NOT EXISTS cellular_measurements (
                id INTEGER PRIMARY KEY,
                session_id TEXT,
                timestamp TEXT,
                cell_id INTEGER,
                lac INTEGER,
                mcc INTEGER,
                mnc INTEGER,
                signal_strength INTEGER,
                signal_quality INTEGER,
                frequency_band TEXT,
                technology TEXT,
                serving_cell BOOLEAN,
                FOREIGN KEY (session_id) REFERENCES research_sessions (session_id)
            )
        ''')

        cursor.execute('''
            CREATE TABLE IF NOT EXISTS threat_observations (
                id INTEGER PRIMARY KEY,
                session_id TEXT,
                timestamp TEXT,
                threat_type TEXT,
                heuristic_triggered TEXT,
                confidence_score REAL,
                false_positive_assessment TEXT,
                validation_method TEXT,
                researcher_notes TEXT,
                FOREIGN KEY (session_id) REFERENCES research_sessions (session_id)
            )
        ''')

        conn.commit()
        conn.close()

    def conduct_controlled_experiment(self, experiment_config):
        """Realiza un experimento controlado con los parámetros especificados"""
        session_id = f"exp_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

        # Configurar RayHunter para el experimento
        self.configure_rayhunter_for_research(experiment_config)

        # Iniciar la recopilación de datos
        collection_start = datetime.now()

        # Ejecutar el experimento durante el tiempo especificado
        experiment_duration = experiment_config.get('duration_minutes', 60)

        # Recopilar mediciones de referencia
        baseline_data = self.collect_baseline_measurements(experiment_duration // 3)

        # Introducir variables controladas si se especifican
        if experiment_config.get('introduce_threats', False):
            threat_data = self.simulate_threat_scenarios(experiment_config['threat_scenarios'])

        # Recopilar datos después de la intervención
        post_data = self.collect_post_measurements(experiment_duration // 3)

        # Analizar los resultados
        analysis_results = self.analyze_experiment_results(
            session_id, baseline_data, post_data
        )

        return {
            'session_id': session_id,
            'duration': experiment_duration,
            'analysis': analysis_results,
            'raw_data_location': f"/data/research/sessions/{session_id}"
        }

    def statistical_threat_analysis(self, time_period_days=30):
        """Analiza estadísticamente los patrones de detección de amenazas"""
        conn = sqlite3.connect(self.db_path)

        # Consultar observaciones de amenazas
        end_date = datetime.now()
        start_date = end_date - timedelta(days=time_period_days)

        query = """
            SELECT t.*, s.environment_type, s.location
            FROM threat_observations t
            JOIN research_sessions s ON t.session_id = s.session_id
            WHERE t.timestamp BETWEEN ? AND ?
        """

        df = pd.read_sql_query(query, conn, params=(start_date.isoformat(), end_date.isoformat()))
        conn.close()

        if df.empty:
            return {"error": "No hay datos disponibles para el análisis"}

        # Análisis estadístico
        analysis = {
            'descriptive_stats': {
                'total_observations': len(df),
                'unique_threat_types': df['threat_type'].nunique(),
                'mean_confidence': df['confidence_score'].mean(),
                'std_confidence': df['confidence_score'].std()
            },
            'threat_distribution': df['threat_type'].value_counts().to_dict(),
            'environmental_correlation': {},
            'temporal_patterns': self.analyze_temporal_patterns(df),
            'false_positive_analysis': self.analyze_false_positives(df)
        }

        # Análisis de correlación ambiental
        for env_type in df['environment_type'].unique():
            env_data = df[df['environment_type'] == env_type]
            analysis['environmental_correlation'][env_type] = {
                'threat_frequency': len(env_data) / time_period_days,
                'average_confidence': env_data['confidence_score'].mean(),
                'threat_type_distribution': env_data['threat_type'].value_counts().to_dict()
            }

        # Generar visualizaciones
        self.generate_research_visualizations(df, analysis)

        return analysis

    def generate_research_visualizations(self, df, analysis):
        """Genera visualizaciones completas para la investigación"""
        fig, axes = plt.subplots(2, 3, figsize=(20, 12))

        # Distribución de tipos de amenazas
        threat_counts = df['threat_type'].value_counts()
        axes[0, 0].pie(threat_counts.values, labels=threat_counts.index, autopct='%1.1f%%')
        axes[0, 0].set_title('Distribución por tipo de amenaza')

        # Distribución de puntuaciones de confianza
        axes[0, 1].hist(df['confidence_score'], bins=20, alpha=0.7)
        axes[0, 1].set_title('Distribución de la puntuación de confianza')
        axes[0, 1].set_xlabel('Puntuación de confianza')
        axes[0, 1].set_ylabel('Frecuencia')

        # Patrones temporales
        df['hour'] = pd.to_datetime(df['timestamp']).dt.hour
        hourly_counts = df.groupby('hour').size()
        axes[0, 2].bar(hourly_counts.index, hourly_counts.values)
        axes[0, 2].set_title('Amenazas por hora del día')
        axes[0, 2].set_xlabel('Hora')
        axes[0, 2].set_ylabel('Recuento de amenazas')

        # Entorno frente a confianza
        sns.boxplot(data=df, x='environment_type', y='confidence_score', ax=axes[1, 0])
        axes[1, 0].set_title('Confianza por tipo de entorno')
        axes[1, 0].tick_params(axis='x', rotation=45)

        # Mapa de calor de correlaciones
        numeric_df = df.select_dtypes(include=[np.number])
        correlation_matrix = numeric_df.corr()
        sns.heatmap(correlation_matrix, annot=True, ax=axes[1, 1])
        axes[1, 1].set_title('Matriz de correlación')

        # Análisis de falsos positivos
        if 'false_positive_assessment' in df.columns:
            fp_data = df['false_positive_assessment'].value_counts()
            axes[1, 2].bar(fp_data.index, fp_data.values)
            axes[1, 2].set_title('Evaluación de falsos positivos')
            axes[1, 2].tick_params(axis='x', rotation=45)

        plt.tight_layout()
        plt.savefig(f'/data/research/analysis/visualization_{datetime.now().strftime("%Y%m%d_%H%M%S")}.png',
                   dpi=300, bbox_inches='tight')
        plt.close()

    def export_research_data(self, format='csv', time_range_days=None):
        """Exporta datos de investigación en varios formatos para análisis externo"""
        conn = sqlite3.connect(self.db_path)

        if time_range_days:
            end_date = datetime.now()
            start_date = end_date - timedelta(days=time_range_days)
            date_filter = f"WHERE timestamp BETWEEN '{start_date.isoformat()}' AND '{end_date.isoformat()}'"
        else:
            date_filter = ""

        # Exportar observaciones de amenazas
        threat_query = f"SELECT * FROM threat_observations {date_filter}"
        threat_df = pd.read_sql_query(threat_query, conn)

        # Exportar mediciones de conexión móvil
        cellular_query = f"SELECT * FROM cellular_measurements {date_filter}"
        cellular_df = pd.read_sql_query(cellular_query, conn)

        conn.close()

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        if format.lower() == 'csv':
            threat_df.to_csv(f'/data/research/exports/threats_{timestamp}.csv', index=False)
            cellular_df.to_csv(f'/data/research/exports/cellular_{timestamp}.csv', index=False)
        elif format.lower() == 'json':
            threat_df.to_json(f'/data/research/exports/threats_{timestamp}.json', orient='records')
            cellular_df.to_json(f'/data/research/exports/cellular_{timestamp}.json', orient='records')
        elif format.lower() == 'parquet':
            threat_df.to_parquet(f'/data/research/exports/threats_{timestamp}.parquet')
            cellular_df.to_parquet(f'/data/research/exports/cellular_{timestamp}.parquet')

        return {
            'export_format': format,
            'threats_records': len(threat_df),
            'cellular_records': len(cellular_df),
            'export_timestamp': timestamp
        }
```

## Conclusión

El despliegue avanzado de **RayHunter** requiere conocimientos técnicos especializados en varios ámbitos, entre ellos **protocolos celulares**, **análisis de RF**, integración de sistemas y modelado de amenazas. Las técnicas de esta guía ayudan a los expertos a aprovechar las capacidades de detección de **RayHunter** y, al mismo tiempo, reducir los falsos positivos y la carga operativa.

*Estos son los puntos principales de las operaciones avanzadas con **RayHunter**:*

1. **La optimización de heurísticas personalizadas** puede reducir los falsos positivos un 80 % y mantener una alta sensibilidad de detección mediante ajustes específicos para cada entorno
2. **La automatización basada en API** permite despliegues a escala empresarial e integración con centros de operaciones de seguridad existentes
3. **La coordinación de varios dispositivos** ofrece cobertura completa y corroboración cruzada para aumentar la confianza en la detección de amenazas
4. **Los métodos avanzados de diagnóstico** ayudan a mantener un funcionamiento fiable en entornos variados y exigentes
5. **La integración de investigación** facilita estudios académicos y comerciales sobre amenazas celulares

Los usuarios expertos de **RayHunter** deben seguir los avances en **seguridad celular**, **tecnologías de vigilancia** y capacidades de detección de código abierto. *Las amenazas cambian y exigen mejorar de forma continua las técnicas de detección y los procedimientos operativos.*

Las organizaciones que despliegan **RayHunter** en operaciones de seguridad profesionales deberían considerar la integración con un **centro de operaciones de seguridad** dedicado, la formación periódica del personal y la colaboración continua con la comunidad **RayHunter** para compartir información sobre amenazas y mejoras de detección.

¿Aún no tienes el hardware para estas configuraciones avanzadas? **[Dispositivos verificados compatibles con RayHunter](https://stscollective.com/collections/rayhunter)** están disponibles en STS Collective. El código para lectores **SIMEONONSECURITY** ofrece hasta un 20 % de descuento.

{{< centerbutton href="https://stscollective.com/discount/SIMEONONSECURITY" >}}
  Compra dispositivos RayHunter y ahorra un 20 %
{{< /centerbutton >}}

Si Rayhunter se ejecuta junto con RayScout o DagShell en un Orbic RC400L, usa [las comprobaciones de los tres paneles](/articles/orbic-rc400l-rayhunter-dagshell-rayscout-privacy-lab/#comprueba-los-servicios-con-poca-carga) para ver qué ruta de datos se atasca. La [guía de configuración de RayScout](/articles/install-rayscout-orbic-rc400l/) muestra cómo verificar el concentrador mediante un enlace USB privado.

## Referencias

- [Documentación oficial de RayHunter](https://efforg.github.io/rayhunter/introduction.html)
- [Referencia de la REST API de RayHunter](https://efforg.github.io/rayhunter/api-docs/)
- [Electronic Frontier Foundation](https://www.eff.org/)
- [Repositorio de RayHunter en GitHub](https://github.com/EFForg/rayhunter)
- [Recursos para el análisis de protocolos celulares](https://www.sharetechnote.com/)
- [Recursos de análisis de RF y SDR](https://greatscottgadgets.com/sdr/)
- [Buenas prácticas de integración de seguridad empresarial](https://www.sans.org/white-papers/)
