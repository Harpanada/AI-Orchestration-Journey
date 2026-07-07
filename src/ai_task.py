import asyncio
import aiohttp
import time
 
waktu_mulai = time.perf_counter()
async def build_result(model_name):
    return f'From{model_name}'
        

async def call_ai_models(model_name, duration):
    result={}
    await asyncio.sleep(duration)
    prompt_result= await build_result(model_name)
    result[model_name]=prompt_result
    return result

async def main():
    task1= asyncio.create_task(call_ai_models('Gemini',5))
    task2= asyncio.create_task(call_ai_models('Llama',2))
    task3= asyncio.create_task(call_ai_models('Groq',8))
    taskses=[task1,task2,task3]
    print('Calling model..')
    result_from_models= await asyncio.gather(*taskses)
    for i in range(len(result_from_models)):
        for key,val in result_from_models[i].items():
                print(f'{key} : {val}')
        
    # await task1
    # await task2
    # await task3

asyncio.run(main())

waktu_selesai = time.perf_counter()
durasi = waktu_selesai - waktu_mulai
print(f"Total durasi eksekusi: {durasi:.4f} detik.")