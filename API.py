import requests 
import csv

url = 'https://jsonplaceholder.typicode.com/comments' 

response = requests.get(url)
comments = response.json()

try:
    with open('comments.csv', mode='w', newline='', encoding='utf-8') as arquivo:
        tipos_dados = ["postId", "id", "name", "email", "body"]
        writer = csv.DictWriter(arquivo, fieldnames=tipos_dados)
        writer.writeheader()
        writer.writerows(comments)
        
except UnicodeDecodeError:
    print("Erro: problema na codificação do arquivo")

