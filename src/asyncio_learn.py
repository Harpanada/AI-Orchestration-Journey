import asyncio
import time
 
waktu_mulai = time.perf_counter()
asyncio.get_event_loop().time()
async def ambil_data():
    print('Mengambil Data..')
    await asyncio.sleep(5)
    print({'Data' : 'Hello'})
    return await sapa('By Liyovan')
    

async def print_number():
    for i in range(10):
        await asyncio.sleep(1)
        print(i)

async def sapa(nama):
     print("Hallo: ", nama)

async def main():   
    task1= asyncio.create_task(print_number())
    task2= asyncio.create_task(ambil_data())
    
    print('Hello ...')
    # await asyncio.gather(task1,task2)
    await task1
    print('... World!')
    await task2

asyncio.run(main())


waktu_selesai = time.perf_counter()
durasi = waktu_selesai - waktu_mulai
print(f"Total durasi eksekusi: {durasi:.4f} detik.")