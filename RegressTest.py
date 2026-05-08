import json
import os
import platform

def preReadMethods(data):
#Чтерие методов
    metods={}
    for item in data["methods"]:
        name=item.get('name')

        #Собираю справочник значений для метода
        for mValue in item.get('method_values'):
            method_values=mValue

        #Собираю справочник ответов метода
        for mValue in item.get('returns'):
            returns=mValue

        #Собираю справочник методов, которые должны успешно отработать ранее
        mand_previous=item.get('mand_previous')

        #Тянем остальные значения
        queue=item.get('queue')
        client_id_suffix=item.get('client_id_suffix')
        text_border=item.get('text_border')
        headline=item.get('headline')
        verify=item.get('verify')

        values={}
        values["name"]=name
        values["method_values"]=method_values
        values["returns"]=returns
        values["mand_previous"]=mand_previous
        values["queue"]=queue
        values["text_border"]=text_border
        values["headline"]=headline
        values["verify"]=verify

        mmetod={}
        mmetod={name:values}
        metods.update(mmetod)

    #Сортируем рузкльтат
    return metods

def preReadURL(data):
#Чтениe URL
    url={}
    for item in data["URL"]:
        type={}
        type=item.get('type')
        values={}
        mURL={}

        for value in item.get('values'):
            mValue={}
            mValue={value.get("stend"):value.get("URL")}
            values.update(mValue)
            #print(values)
        
        mURL={type:values}
        url.update(mURL)
    return url

def preReadSettings(data):
#Читаем первичные настройки
    settings={}
    for item in data["settings"]:
        #Здесь нужно вычитать все параметры, вне зависимости от их количества и имён
        id=item.get('id')
        setting={}
        keys=list(item.keys())
        for key in keys:
            mValue=item.get(key)
            msetting={}
            msetting={key:mValue}
            setting.update(msetting)
        sett={}
        sett={id:setting}
        settings.update(sett)
    return settings

def preReadHeaders(data):
#Вычитывает заголовки
    headers={}
    for item in data["headlines"]:
        id=item.get("id")
        for mValue in item.get('values'):
            value=mValue
        mHeader={}
        mHeader={id:value}
        headers.update(mHeader)
    return headers

def preReadClients(data):
#Читаем клинентов
    clients={}
    for item in data["clients"]:
        id=item.get("id")
        values={}
        values["id"]=id
        values["name"]=item.get("name")
        values["client_id"]=item.get("client_id")
        values["client_secret"]=item.get("client_secret")
        values["legalId"]=item.get("legalId")
        values["account"]=item.get("account")
        values["merchantId"]=item.get("merchantId")
        stands={}
        for mValue in item.get('stands'):
            stValue={}
            mSetnd=mValue.get("stend")
            mMethods=mValue.get("methods")
            mType=mValue.get("type")
            key= mSetnd + "." + mType
            mSettings_id=mValue.get("settings_id")
            stValue["stend"]=mSetnd
            stValue["type"]=mType
            stValue["settings_id"]=mSettings_id
            stValue["methods"]=mMethods
            lineStald={}
            lineStald={key:stValue}
            stands.update(lineStald)
        values["stands"]=stands
        mClient={}
        mClient={id:values}
        clients.update(mClient)
    return clients


#############################################################################################################
#Чистим консоль
if platform.system() == "Windows":
    os.system('cls')
else:
    os.system('clear')

setting_files={'headlines':"Headlines.json", 'methods':"methods.json",'url':"URL.json",'settings':"Settings.json",'clients':"Clients.json"}

dir=os.path.dirname(os.path.abspath(__file__))

#Готовим большой словарь с цепочками от клиента до методов
#Готовим коллекцияю методов
with open(dir + "\\" + setting_files["methods"], 'r', encoding='utf-8') as file:
    data = json.load(file)
    metods=preReadMethods(data)

file.close

#Собираем URL
with open(dir + "\\" + setting_files["url"], 'r', encoding='utf-8') as file:
    data = json.load(file)
    url=preReadURL(data)

file.close

#Собираем первичные настройки
with open(dir + "\\" + setting_files["settings"], 'r', encoding='utf-8') as file:
    data = json.load(file)
    settings=preReadSettings(data)

file.close

#Собираем заголовки
with open(dir + "\\" + setting_files["headlines"], 'r', encoding='utf-8') as file:
    data = json.load(file)
    headlines=preReadHeaders(data)

file.close

#Собираю клиентов
with open(dir + "\\" + setting_files["clients"], 'r', encoding='utf-8') as file:
    data = json.load(file)
    preReadClients(data)
    clients=preReadClients(data)

file.close

#Первый сбор коллекций
#Дополняю коллекцию методов заголовками
for method_key, method_data in metods.items():

    leadline_id = method_data["headline"]
    
    #Проходим по коллекции заголовков
    if leadline_id!="":
        hedline_in={}
        hedline_in={"hedline_text":headlines[leadline_id]}
        metods[method_key].update(hedline_in)

#Основная коллекция, с которой будем работать - клиенты
for client_id, client_data in clients.items():
    #Проходимо по клиентам, забираем стенды
    #print(clients[client_id])
    stands_data = client_data.get('stands')
        
    for stand_key, stand_data in stands_data.items():
        #Проходим по стендам, собираем их методы
        methods=stand_data.get("methods")
        setting_id=stand_data.get("settings_id")

        for method in methods: #Цикл по методам из запроса                     
            #Докопались до методов из Json. Теперь расширяем подкласс стендов
            #Собираем нужные методы из Json
            insMethodCode={}

            for metod_key, locMetod in metods.items(): #Обращаемся к json
                insColMethod={}
                insMethod=locMetod
                insMethodKey=metod_key
                insColMethod={metod_key:locMetod}
                
                for mName in methods: #Ищем по всей коллекции методов
                    if mName==metod_key:
                        insMethodCode.update(insColMethod)
            clients[client_id]['stands'][stand_key].update(insMethodCode)
        
        for 
        quitw   q

print(clients)
                
                    

                
  

