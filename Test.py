import requests
import httpx
import http.client
import aiohttp
import asyncio
import socket
import json

import os
import platform

#Чистим консоль
if platform.system() == "Windows":
    os.system('cls')
else:
    os.system('clear')

#Адрес ресурса
mainURL='https://test3.api.vtb.ru:8443/openapi/cross/spbc/sbp/partners/v1/'
#mainURL='https://test6.api.vtb.ru:8443/openapi/cross/spbc/sbp/partners/v1/'


#настройки

#Для test3
agentId= "A10000000010"
memberId= "100000000005"
legalId= "LB0000004543"
account= "40702810800819000714"
merchantId= "MB0000006988"
templateVersion= "01"
qrcType= "02"
amount= "301"
qrTtl= "5"
currency= "RUB"
requestId= "18012024_1625"
IntrBkSttlmAmt= "1"
CdtrId= "onestep_tp"

#Клиент
client_id='ext.test.f1824a11-7aea-4d50-8078-3f1e96b74e42%40ext.vtb.ru'
client_secret= 'p9280*tih%26LQl8AH'

epa='https://epa-ift-sbp.vtb.ru:443/passport/oauth2/token'
'''
#Для Test6
agentId= "A10000000010"
memberId= "100000000005"
legalId= "LB0000004543"
account= "40802810101300000026"
merchantId= "MB0000006940"
templateVersion= "01"
qrcType= "02"
amount= "301"
qrTtl= "5"
currency= "RUB"
requestId= "18012024_1625"
IntrBkSttlmAmt= "1"
CdtrId= "onestep_tp"

#Клиент
client_id='ext.test.f1824a11-7aea-4d50-8078-3f1e96b74e42'
client_secret= '3aAtBt4p15SO4)-x'

epa='https://epa-rr-sbp.vtb.ru:443/passport/oauth2/token'
'''
#рандомное число - ID клиентский
qId='a1b2c3d4-e5f6-4a7b-8c9d-0e1f2a3b4c5d'

#Авторизация. Получение токена token_create_check
#mBody={'grant_type':'client_credentials', 'client_id':'ext.test.f1824a11-7aea-4d50-8078-3f1e96b74e42%40ext.vtb.ru','client_secret': 'p9280*tih&LQl8AH'}

payload = f'grant_type=client_credentials&client_id={client_id}&client_secret={client_secret}'
headers = {
          'Content-Type': 'application/x-www-form-urlencoded'
          }

response = httpx.post(epa, content=payload, headers=headers, verify=False)

print('Авторизация. Получение токена token_create_check')
print(f"Статус: {response.status_code}")
print(f"Ответ: {response.text}")

#Для удобочитаемости
print()
print()


response_data=response.json()

token=response_data['access_token']
expires_in=response_data['expires_in']
token_type=response_data['token_type']


#Блок тестовых запросов
#Пока сделаем синхнорку

#NSPK_CreateAndGetQrCode
url = f'{mainURL}NSPK_CreateAndGetQRcode'

headers = {
    'X-IBM-Client-Id': 'ext.test.f1824a11-7aea-4d50-8078-3f1e96b74e42',
    'Content-Type': 'application/json',
    'Accept': 'application/json',
    'Authorization': f'{token}'
}

data = {
    "agentId": agentId,
    "memberId": memberId,
    "legalId": legalId,
    "account": account,
    "merchantId": merchantId,
    "templateVersion": templateVersion,
    "qrcType": qrcType,
    "amount": amount,
    "qrTtl": qrTtl,
    "currency": currency,
    "requestId": requestId
}

print("Задержка для Тайка")
print()
#Цикл задержки для того, что бы Тайк не заблочил
for i in range (1,100000000):
  s=0

# Выполняем запрос
response = httpx.post(url, headers=headers, json=data, verify=False)

# Выводим результат
print('Метод  NSPK_CreateAndGetQrCode')
print(f"Статус: {response.status_code}")
print(f"Ответ: {response.text}")

#Для удобочитаемости
print()
print()

#C2B_TestPayment
response_data=response.json()
qrcId_data=response_data['data']
qrcId_sb=qrcId_data['qrcId']


url = f'{mainURL}C2B_TestPayment'

data = {
    "payload":f"https://qr.nspk.ru/{qrcId_sb}"
}


print("Задержка для Тайка")
print()
#Цикл задержки для того, что бы Тайк не заблочил
for i in range (1,100000000):
  s=0

# Выполняем запрос
response = httpx.post(url, headers=headers, json=data, verify=False)

# Выводим результат
print('Метод  C2B_TestPayment')
print(f"Статус: {response.status_code}")
print(f"Ответ: {response.text}")

#Для удобочитаемости
print()
print()

#NSPK_GetPaymentStateV2
url = f'{mainURL}NSPK_GetPaymentStateV2'

data = {
    "qId":f"{qId}",
    "qrcId":f"{qrcId_sb}"
}

print("Задержка для Тайка")
print()
#Цикл задержки для того, что бы Тайк не заблочил
for i in range (1,100000000):
  s=0

# Выполняем запрос
response = httpx.post(url, headers=headers, json=data, verify=False)

#запоминаю ID операции
response_data=response.json()
operationId_Sb=response_data['operationId']

# Выводим результат
print('Метод  NSPK_GetPaymentStateV2')
print(f"Статус: {response.status_code}")
print(f"Ответ: {response.text}")

#Для удобочитаемости
print()
print()

#C2B_RefundRequest
url = f'{mainURL}C2B_RefundRequest'

data = {
    "merchantId": merchantId,
    "legalId": legalId, 
    "Account": account, 
    "IntrBkSttlmAmt": IntrBkSttlmAmt,
    "CdtrId": CdtrId,
    "TxId": f"{operationId_Sb}"
}

#print (data)
print("Задержка для Тайка")
print()
#Цикл задержки для того, что бы Тайк не заблочил
for i in range (1,100000000):
  s=0

# Выполняем запрос
response = httpx.post(url, headers=headers, json=data, verify=False)

# Выводим результат
print('Метод  C2B_RefundRequest')
print(f"Статус: {response.status_code}")
print(f"Ответ: {response.text}")

#запоминаю MsgId
response_data=response.json()
MsgId=response_data['MsgId']

#Для удобочитаемости
print()
print()

#C2B_RefundGetStatus
url = f'{mainURL}C2B_RefundGetStatus'

data = {
    "MsgId": MsgId
}

print("Задержка для Тайка")
print()
#Цикл задержки для того, что бы Тайк не заблочил
for i in range (1,100000000):
  s=0

# Выполняем запрос
response = httpx.post(url, headers=headers, json=data, verify=False)

# Выводим результат
print('Метод  C2B_RefundGetStatus')
print(f"Статус: {response.status_code}")
print(f"Ответ: {response.text}")

#print(socket.gethostbyname('https://epa-ift-sbp.vtb.ru:443'))

#conn=http.client.HTTPConnection('https://epa-ift-sbp.vtb.ru',443)
#payload = 'grant_type=client_credentials&client_id=ext.test.f1824a11-7aea-4d50-8078-3f1e96b74e42%40ext.vtb.ru&client_secret=p9280*tin%26LQl8AH'
#headers = {'Content-Type':'application/x-www-form-urlencoded'}
#conn.request("POST","/passport/oauth2/token",payload,headers)
#res=conn.getresponse()
#data=res.read()
#print (data)
#import aiohttp
#import asyncio

#async def main():
#    async with aiohttp.ClientSession() as session:
#        async with session.post('http://httpbin.org/post', data=b'data') as resp:
#            print(resp.status)
#            print(await resp.text())

#asyncio.run(main())

#response = requests.post('https://epa-ift-sbp.vtb.ru:443/passport/oauth2/token', data=mBody)
#print(response.text)