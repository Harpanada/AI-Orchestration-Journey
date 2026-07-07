import asyncio
import aiohttp
import time

waktu_mulai = time.perf_counter()

api_a_url="https://httpbin.org/delay/3 "
api_b_url="https://httpbin.org/get?msg=HaloInsinyurAI"

async def call_api(sesions,url):
    try:
        async with sesions.get(url) as resp:
            resp.raise_for_status()
            return resp.status,await resp.json()
    except Exception as e:
        print(f'Unpredicted Error {e}')


async def main():
    async with aiohttp.ClientSession() as sesions:
        task_a=asyncio.create_task(call_api(sesions,api_a_url))
        task_b=asyncio.create_task(call_api(sesions,api_b_url))

        taskses=[task_a,task_b]
        model_response= await asyncio.gather(*taskses)
        
        status_response_1=model_response[0][0]
        status_response_2=model_response[1][0]
        data_resp_2=model_response[1][1]['args']['msg']
        print(f'Response Status Model 1 : {status_response_1}\nResponse Status Model 2 : {status_response_2}\nData Model 2 : {data_resp_2} ')
   
asyncio.run(main())





waktu_selesai = time.perf_counter()
durasi = waktu_selesai - waktu_mulai
print(f"Total durasi eksekusi: {durasi:.4f} detik.")