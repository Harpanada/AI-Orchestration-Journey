import asyncio
import aiohttp





api_weather = 'https://api.open-meteo.com/v1/forecast'
parameters={
    "latitude": -6.2,
    "longitude": 106.816666,
    "hourly": ['temperature_2m', 'windspeed_10m'],  
    "timezone": "Asia/Jakarta"
}


async def main():
    async with aiohttp.ClientSession() as session:
        async with session.get('http://httpbin.org/get') as resp:
            print(resp.status)
            print(await resp.text())
        async with session.get(api_weather, params=parameters) as response_weather:
            print(response_weather.status)
            data = await response_weather.json()
            if response_weather.status == 200:
                lat= data['latitude']
                lon= data['longitude']
                timezone= data['utc_offset_seconds']
                elev= data['elevation']
                print(f'Latitude: {lat}, Longitude: {lon}, Timezone: {timezone}, Elevation: {elev}')

asyncio.run(main())