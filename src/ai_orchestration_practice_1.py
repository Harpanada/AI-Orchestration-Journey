import os
import time
import asyncio
import aiohttp

 
waktu_mulai = time.perf_counter()

gemini_url="https://generativelanguage.googleapis.com/v1beta/interactions"
gemini_api_key=os.environ.get('GEMINI_API_KEY')


url_list=[ "https://api.open-meteo.com/v1/forecast?latitude=-6.2146&longitude=106.8451&hourly=temperature_2m,wind_speed_10m&timezone=auto",
          "https://api.open-meteo.com/v1/forecast?latitude=51.5085&longitude=-0.1257&hourly=temperature_2m,wind_speed_10m&timezone=auto",
          "https://api.open-meteo.com/v1/forecast?latitude=35.6895&longitude=139.6917&hourly=temperature_2m,wind_speed_10m&timezone=auto",
         
]
async def fetch(sesion):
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
            return data
        
    except Exception as e:
        print(f'Error When Calling Model: {e}')


async def main():
    async with aiohttp.ClientSession() as sesion:
        weather_task=asyncio.create_task(data_formatter(fetch(sesion)))
        weather_result= await asyncio.gather(weather_task)
        weather_data,weather_resp_status=weather_result[0]         

        if weather_resp_status == 200:
            prompt=f"Kamu reporter lucu. Analisis data ini: {weather_data}. Berikan JSON: {{'laporan': '...', 'sentiment': '...'}}"
            ai_task=asyncio.create_task(call_gemini(sesion,prompt))
            ai_responses=await asyncio.gather(ai_task)

            for i, resp in enumerate(ai_responses):
                 if resp:
                    print(f"Jawaban AI ke-{i+1}: {resp['steps'][1]['content'][0]['text']}")
                 else:
                    print(f"Agen ke-{i+1} gagal memberikan laporan.")
        else:
            print(f'Data tidak valid atau gagal diambil,Error {weather_resp_status}')


if __name__ == "__main__":
    asyncio.run(main())

waktu_selesai = time.perf_counter()
durasi = waktu_selesai - waktu_mulai
print(f"Total durasi eksekusi: {durasi:.4f} detik.")





# client_groq = Groq(
#     api_key=os.environ.get("GROQ_API_KEY"),
# )


# interaction = client_gemini.interactions.create(
#     model="gemini-3.5-flash",
#     input="Explain how AI works in a few words"
# )
# print("Gemini: \n",interaction)




# chat_completion = client_groq.chat.completions.create(
#     messages=[
#         {
#             "role": "user",
#             "content": "Explain how AI works in a few words",
#         }
#     ],
#     model="llama-3.3-70b-versatile",
# )

# print("Llama-Groq: \n",chat_completion.choices[0].message.content)