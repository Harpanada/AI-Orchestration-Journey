


data=[{'id': 'v1_Chd6NzlOYXVDeUNMYUY0LUVQZ3EzZTRRTRIXejc5TmF1Q3lDTGFGNC1FUGdxM2U0UU0', 
  'status': 'completed', 
  'usage': {
      'total_tokens': 282, 
      'total_input_tokens': 54, 
      'input_tokens_by_modality': [{
          'modality': 'text', 'tokens': 54}], 
          'total_cached_tokens': 0, 
          'total_output_tokens': 228, 
          'total_tool_use_tokens': 0, 
          'total_thought_tokens': 0}, 
  'created': '2026-07-08T03:11:11Z', 
  'updated': '2026-07-08T03:11:11Z', 
  'service_tier': 'standard', 
  'steps': [{
      'signature': 'CiRlMjQ4MzBhNy01Y2Q2LTQyZmUtOTk4Yi1lZTUzOWU3MmI5YzM=',
      'type': 'thought'}, 
      {'content': [{
              'text': 'Wih, mantap jiwa! Reporter paling gemoy sedunia melaporkan langsung dari... "Europe/London"! Tapi jangan salah, London lagi gak mendung lho, suhunya aja 19.5 derajat Celcius! Adem ayem kayak lagi ngeteh cantik.\n\nAnginnya kenceng nih, 6.5 meter per detik. Jadi kalau kamu lagi jalan-jalan di sana, siap-siap rambutmu bergoyang syahdu kayak di iklan sampo. Tapi overall sih, cuaca London kali ini lagi bersahabat banget, gak bikin keringetan tapi juga gak bikin menggigil.\n\nIni dia laporan lengkapnya dalam format JSON yang kece badai:\n\n```json\n{\n  "laporan": "Cuaca London hari ini cerah dan sepoi-sepoi! Suhu 19.5 derajat Celcius bikin adem, tapi angin 6.5meter per detik siap bikin rambutmu melambai manja. Cocok buat jalan-jalan santai sambil menikmati pemandangan!",\n  "sentiment": "positif"\n}\n```', 
              'type': 'text'}], 
              'type': 'model_output'}], 
  'object': 'interaction', 
  'model': 'gemini-2.5-flash-lite'}]

text= data[0]['steps'][1]['content'][0]['text']
print(text)