import json
from pathlib import Path
# LANGKAH PERTAMA: Ubah string menjadi objek Python (Dictionary)

# Membuka dan membaca file JSON
with open('response.json') as file:
    data_json = json.load(file)

# Menampilkan data
print(f'API Version: {data_json['metadata']['api_version']}')
print(f'Data Sample Name: {data_json['data'][0]['name']}')
print(f'Second Capabilities of Model 2: {data_json['data'][1]['capabilities'][1]}')


for agent in data_json['data']:
    name=agent['name']
    
    latency=agent['metrics']['latency_ms']
    latency_sum += latency
    speed=''
    
    if latency < 200:
        speed = 'Agen Cepat'
    else:
        speed = 'Agen Lambat'
    
    print(f'Nama Agent: {name} \n Latency Agent: {latency} \n Speed Agent: {speed}' )
average_latency=latency_sum / len(data_json['data'])
print(f'Average Agents Latency {average_latency}')


