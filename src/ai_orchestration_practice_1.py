import os
import time
import asyncio
import aiohttp
import json

 
waktu_mulai = time.perf_counter()

 



async def fetch(sesion):
     #Weather API Url
     url_list=[ "https://api.open-meteo.com/v1/forecast?latitude=-6.2146&longitude=106.8451&hourly=temperature_2m,wind_speed_10m&timezone=auto",
          "https://api.open-meteo.com/v1/forecast?latitude=51.5085&longitude=-0.1257&hourly=temperature_2m,wind_speed_10m&timezone=auto",
          "https://api.open-meteo.com/v1/forecast?latitude=35.6895&longitude=139.6917&hourly=temperature_2m,wind_speed_10m&timezone=auto",
         ]
     for url in url_list:
        try:
            async with sesion.get(url) as response:
                response.raise_for_status()
                return response.status, await response.json()
        except Exception as e:
            print(f"Gagal akses {url}: {e}. Mencoba cadangan...")

     return 500, None # Jika semua gagal

async def data_formatter(raw_data):
    status, json_data = await raw_data
    if json_data is None:
        print(f"Gagal ambil data cuaca. Status: {status}")
        return None #
    print(f'Weather API Response Status:{status}') 

    final_data={
        'Timezone': json_data['timezone'],
        'Wind_Speed' : json_data['hourly']['wind_speed_10m'][0],
        'Temperature':  json_data['hourly']['temperature_2m'][0]
    }
    return final_data,status

async def call_gemini(sesion,prompt):
    #LLM API Url&Key
    gemini_url="https://generativelanguage.googleapis.com/v1beta/interactions"
    gemini_api_key=os.environ.get('GEMINI_API_KEY')    

    headers={
        'x-goog-api-key':gemini_api_key,
        'Content-Type': 'application/json' 
    }
    
    payload={
        'model': 'gemini-3.1-flash-lite',
        'input': prompt,
        "response_format": {
             "type": "text",
             "mime_type": "application/json",
        }
    }
    try:
        async with sesion.post(gemini_url,headers=headers, json=payload) as response:
            response.raise_for_status()
            data= await response.json()
            return response.status,data
        
    except Exception as e:
        print(f'Error When Calling Model: {e}')
        return response.status

async def send_to_make(sesion, json_data):
    #Webhook API Url
    webhook_url="https://hook.eu1.make.com/6kfi95drx36ugyph1nnc5xtj320ac3ol"

    try:
        async with sesion.post(webhook_url,json=json_data) as response:
            if response.status== 200:
                print('Data Berhasil di kirim ke Make.com')
                return f'Success: {response.status}'
            else:
                print(f'Data gagal dikirim. Status: {response.status}')
                return f'Filed: {response.status}'
    except Exception as e:
        return f'Error Webhook{e}'
    

async def main():
    async with aiohttp.ClientSession() as sesion:
        weather_task=asyncio.create_task(data_formatter(fetch(sesion)))
        weather_result= await asyncio.gather(weather_task)
        weather_data,weather_resp_status=weather_result[0]         

        if weather_resp_status == 200:
            prompt=f"Kamu reporter lucu. Analisis data ini: {weather_data}. Berikan JSON: {{'laporan': '...', 'sentiment': '...'}}"
            ai_task=asyncio.create_task(call_gemini(sesion,prompt))

            ai_result=await asyncio.gather(ai_task)
            ai_resp_status,ai_resp_data=ai_result[0]
            # print()
            if ai_resp_status == 200:
                ai_text_response = ai_resp_data['steps'][1]['content'][0]['text']
                print(f"Jawaban AI (Raw Text): {ai_text_response}")

                try:
                    json_data = json.loads(ai_text_response)
                    print(f'Json Data: {json_data}')
                    webhook_task= asyncio.create_task(send_to_make(sesion=sesion,json_data=json_data))
                    webhook_result= await asyncio.gather(webhook_task)
                    print(webhook_result[0])
                except json.JSONDecodeError as e:
                    print(f"Gagal membedah JSON dari AI: {e}")
            else:
                print(f'Data Error: {ai_resp_status}')
            # for i, resp in enumerate(ai_responses):
            #      if resp:
            #         print(f"Jawaban AI ke-{i+1}: {resp['steps'][1]['content'][0]['text']}")
            #      else:
            #         print(f"Agen ke-{i+1} gagal memberikan laporan.")
        else:
            print(f'Data tidak valid atau gagal diambil,Error {weather_resp_status}')


if __name__ == "__main__":
    asyncio.run(main())

waktu_selesai = time.perf_counter()
durasi = waktu_selesai - waktu_mulai
print(f"Total durasi eksekusi: {durasi:.4f} detik.")