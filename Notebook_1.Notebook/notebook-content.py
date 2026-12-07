# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {}
# META }

# CELL ********************

%pip install azure-eventhub

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }

# CELL ********************

import json, time, random
from datetime import datetime, timezone
from azure.eventhub import EventHubProducerClient, EventData

# Wklej tutaj NOWY Connection String (po regeneracji klucza)
CONNECTION_STR = "<INSERT_EVENTSTREAM_CONNECTION_STRING>"

def generate_event(eq: str) -> dict:
    base_temp = random.uniform(60, 80)
    anomaly = random.random() < 0.10
    if anomaly: base_temp += random.uniform(10, 25)
    
    return {
        "event_id": f"{eq}-{int(time.time()*1000)}",
        "event_time": datetime.now(timezone.utc).isoformat(),
        "facility_id": random.choice(["FAC-01", "FAC-02", "FAC-03"]),
        "equipment_id": eq,
        "event_type": "Anomaly" if anomaly else "Telemetry",
        "severity": "High" if base_temp >= 85 else "Medium" if base_temp >= 75 else "Low",
        "temperature_c": round(base_temp, 1),
        "vibration_mm_s": round(random.uniform(1.5, 10.5), 1),
        "pressure_bar": round(random.uniform(2.0, 6.0), 2),
        "energy_kw": round(random.uniform(10, 60), 1),
        "status": "Critical" if base_temp >= 85 else "Warning" if base_temp >= 75 else "Running"
    }

print("Rozpoczynam wysyłanie danych do Eventstream...")

producer = EventHubProducerClient.from_connection_string(CONNECTION_STR)
with producer:
    for i in range(5): # Wyślemy 5 tur po 4 maszyny
        batch = producer.create_batch()
        for eq in ["EQ-001", "EQ-002", "EQ-003", "EQ-004"]:
            batch.add(EventData(json.dumps(generate_event(eq))))
        
        producer.send_batch(batch)
        print(f"Wysłano turę {i+1}/5")
        time.sleep(2)

print("Zakończono!")

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
