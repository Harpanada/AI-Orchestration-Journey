import asyncio
import time
 
waktu_mulai = time.perf_counter()

def ambil_data():
    print('Mengambil Data..')
    time.sleep(0.5)
    print({'Data' : 'Hello'})

def hitung():
    for i in range(10):
        time.sleep(0.1)
        print(i)

print('Hello ...')
hitung()
print('... World!')
ambil_data()

waktu_selesai = time.perf_counter()
durasi = waktu_selesai - waktu_mulai
print(f"Total durasi eksekusi: {durasi:.4f} detik.")