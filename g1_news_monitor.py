#𝑭𝒆𝒊𝒕𝒐 𝒑𝒐𝒓 𝑽𝒊𝒏𝒊𝒄𝒊𝒖𝒔 𝑺𝒂𝒏𝒕𝒐𝒔-𝑻𝒆𝒄𝒉
#📰 𝑴𝑶𝑵𝑰𝑻𝑶𝑹 𝑫𝑬 𝑵𝑶𝑻𝑰́𝑪𝑰𝑨𝑺 𝑮1
#𝙋𝙧𝙞𝙢𝙚𝙞𝙧𝙖 𝙖𝙥𝙡𝙞𝙘𝙖𝙘̧𝙖𝙤 𝙙𝙚 𝘾𝙨𝙫

import requests
from bs4 import BeautifulSoup
import csv
import pandas as pd
import time

def Noticias():
    url = 'https://g1.globo.com/'
    response = requests.get(url)
    soup = BeautifulSoup(response.text, 'html.parser')
    noticias = soup.find_all('a', class_='feed-post-link')
    while True:
        if len(noticias) > 0:
            print("✅ Noticias Atualizadas!")
        
            lista_noticias = []
            
            for i, noticia in enumerate(noticias[:5]):
                titulo = noticia.text.strip()
                link = noticia.get('href', '') 
                
                print(f"{i+1}. 📰 |{titulo}")
                print("-------------------------------")
                lista_noticias.append({
                    'numero': i+1,
                    'titulo': titulo,
                    'link': link
                })
            with open('noticias.csv', 'w', newline='', encoding='utf-8') as arquivo:
                colunas = ['numero', 'titulo', 'link']
                escritor = csv.DictWriter(arquivo, fieldnames=colunas)
                
                escritor.writeheader()
                for info in lista_noticias:
                    escritor.writerow(info)
            time.sleep(1)
            print("✅ |Arquivo 'noticias.csv' salvo com sucesso!")
            print("---------------------------------------------")
            df = pd.DataFrame(lista_noticias)
            df.to_csv('noticias_pandas.csv', index=False)
            time.sleep(1)
            print("✅ |Arquivo 'noticias_pandas.csv' salvo com pandas!")
            print("---------------------------------------------")
            print("⏱️  |Proxima atualzaçao sera em 24 Horas")
            time.sleep(86400)
            Noticias()
Noticias()
