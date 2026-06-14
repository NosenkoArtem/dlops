import json

import requests

port = 8070
BASE_URL = f'http://localhost:{port}'

# fastapi-01
# r = requests.get(f'{BASE_URL}/hello')
# print(r, type(r))
# print(r.text, type(r.text))
# print(json.loads(r.text), type(json.loads(r.text)))
# print(json.loads(r.text)['message'])
# print(type(r.text), type(r.json()))
# print(type(json.loads(r.text)))

# fastapi-02
# r = requests.get(f'{BASE_URL}/items/1')
# print(r.json())
#
# r = requests.get(f'{BASE_URL}/items/1?q=2&a=2')
# print(r.json())
# #
# r = requests.get(f'{BASE_URL}/items/1', params=dict(q=3, s=10, d=8))
# print(r.url)
# print(r.json())
#
# body = {
#     'price': 12312,
#     'name': 'zxc',
#     'is_offer': None,
# }
# # #
# r = requests.post(f'{BASE_URL}/items/3', data=body)
# print(r.json())
# # # #
# print(str(body), type(body))
# print(json.dumps(body), type(json.dumps(body)))
# r = requests.post(f'{BASE_URL}/items/3', data=json.dumps(body))
# print(r.json())
# # # #
# r = requests.post(f'{BASE_URL}/items_new/3', json=body)
# print(r.text, r.status_code)

# fastapi-03-bad/ fastapi-04
# body = dict(name='шахматы')
# r = requests.post(f'{BASE_URL}/wiki', json=body)
# print(r.json())
# print(r.status_code)
# #
# body = dict(name='шахматы')
# r = requests.get(f'{BASE_URL}/wiki/шахматы')
# print(r.json())

# r = requests.post(f'{URL}/wiki', json={'name': 'Томск'})
# print(r.status_code, r.json(), r.request.body)
# file = open('image.png', 'rb')
#
# r = requests.post(f'{BASE_URL}/poster/predict', files={'image': file.read()})
# print(r.url)
# print(r.json())
# file.close())

