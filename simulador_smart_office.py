# Importando as bibliotecas necessárias
import pandas as pd
import numpy as np
import datetime

print("Iniciando a geração de dados simulados para o projeto Smart Office...")

# --- 1. Configuração dos Parâmetros da Simulação ---

# Definindo o período da simulação: 7 dias com registros a cada 15 minutos
start_date = datetime.datetime.now() - datetime.timedelta(days=7)
end_date = datetime.datetime.now()
time_step = datetime.timedelta(minutes=15)

# Criando a lista de timestamps para o período definido
timestamps = pd.to_datetime(np.arange(start_date, end_date, time_step))

# IDs para os diferentes sensores que estamos simulando
sensor_ids = {
    'temperature': 'TEMP_001',
    'luminosity': 'LUM_001',
    'occupation': 'OCC_001'
}

# --- 2. Lógica de Simulação com Variação Lógica ---

records = []

for ts in timestamps:
    hour = ts.hour
    day_of_week = ts.weekday() # 0 = Segunda, 6 = Domingo

    # Lógica para o sensor de Temperatura
    base_temp = 22
    if 0 <= hour < 6:
        temp_variation = np.random.uniform(-2, 0.5)
    elif 12 <= hour < 18:
        temp_variation = np.random.uniform(0, 2.5)
    else:
        temp_variation = np.random.uniform(-1, 1)
    
    temperature = round(base_temp + temp_variation, 2)
    records.append([ts, sensor_ids['temperature'], temperature])

    # Lógica para o sensor de Luminosidade (em Lux)
    if 7 <= hour < 19:
        luminosity = np.random.randint(300, 800)
    else:
        luminosity = 0
    records.append([ts, sensor_ids['luminosity'], luminosity])

    # Lógica para o sensor de Ocupação (Booleano: 1 para ocupado, 0 para livre)
    is_weekend = day_of_week >= 5
    is_business_hours = 8 <= hour < 18

    if is_business_hours and not is_weekend:
        occupation = np.random.choice([0, 1], p=[0.15, 0.85])
    else:
        occupation = np.random.choice([0, 1], p=[0.95, 0.05])
    records.append([ts, sensor_ids['occupation'], occupation])

# --- 3. Criação do DataFrame e Salvamento em CSV ---

df = pd.DataFrame(records, columns=['timestamp', 'sensor_id', 'value'])

output_filename = 'smart_office_data.csv'
df.to_csv(output_filename, index=False)

print(f"Dados gerados com sucesso! {len(df)} registros foram salvos em '{output_filename}'.")