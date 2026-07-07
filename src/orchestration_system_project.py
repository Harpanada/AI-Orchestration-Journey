import asyncio
import aiohttp
import time

waktu_mulai = time.perf_counter()

#API Url
url_jkt="https://api.open-meteo.com/v1/forecast?latitude=-6.2146&longitude=106.8451&hourly=temperature_2m,wind_speed_10m&timezone=auto&start_date=2026-06-30&end_date=2026-07-14"
url_tky="https://api.open-meteo.com/v1/forecast?latitude=35.6895&longitude=139.6917&hourly=temperature_2m,wind_speed_10m&timezone=auto&start_date=2026-06-30&end_date=2026-07-14"
url_lndn="https://api.open-meteo.com/v1/forecast?latitude=51.5085&longitude=-0.1257&hourly=temperature_2m,wind_speed_10m&timezone=auto&start_date=2026-06-30&end_date=2026-07-14"

async def fetch(sesion,url):
    try:
        async with sesion.get(url) as response:
            response.raise_for_status()
            return response.status,await response.json()
    except Exception as e:
        print(f"Unexpected Error {e}")

async def safety_scout(wind_speed):
    wether_status=''
    if wind_speed <= 38:
        wether_status= 'Aman'
    elif wind_speed > 38 <=61 :
        wether_status= 'Angin Kuat'
    elif wind_speed >61 <=88:
        wether_status= 'Angin Sangat Kuat'
    else:
        wether_status='Badai, Gak Aman'
    return wether_status

async def outfit_suggestion(temperature):
    outfit=''
    if temperature >=20 <= 30:
        outfit= 'Spring Outfit'
    elif temperature >30 :
        outfit= 'Summer Outfit'
    else:
        outfit= 'Winter Outfit'
    return outfit

async def data_formatter(timezone,wind_speed,temperature):
    final_data={
        'Timezone': timezone,
        'Safety' : await safety_scout(wind_speed),
        'Outfit':  await outfit_suggestion(temperature)
    }
    return final_data

async def main():
    async with aiohttp.ClientSession() as sesion:
        fetch_jkt=asyncio.create_task(fetch(sesion,url_jkt))
        fetch_tky=asyncio.create_task(fetch(sesion,url_tky))
        fetch_lndn=asyncio.create_task(fetch(sesion,url_lndn))
        
        fetch_group=[fetch_jkt,fetch_lndn,fetch_tky]
        fetch_response= await asyncio.gather(*fetch_group)
        # print(fetch_response)
    for i, data in enumerate(fetch_response):
        status, json_data = data  # Memecah tuple (status, json_data)
        print(f"Respon dari API ke-{i} | Status: {status}")

        timezone= json_data['timezone']
        wind_speed=json_data['hourly']['wind_speed_10m'][0]
        temperature=json_data['hourly']['temperature_2m'][0]

        analysys_result= await data_formatter(timezone,wind_speed,temperature)
        print(analysys_result)


asyncio.run(main())




waktu_selesai = time.perf_counter()
durasi = waktu_selesai - waktu_mulai
print(f"Total durasi eksekusi: {durasi:.4f} detik.")