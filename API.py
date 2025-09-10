import requests  #biblioteca requests faz as requisiçoes pelo http
import csv
import pandas as pd

url = 'https://jsonplaceholder.typicode.com/comments' 

response = requests.get(url) #faz a requisição GET para a URL fornecida
comments = response.json() 

'''posso usar pandas para organizar os arquivos, 
então vou fazer uma requisição normal, transformar em csv
ai sim passar pro pandas fazer a organização'''

try:
    with open('comments.csv', mode='w', newline='', encoding='utf-8') as arquivo:
        colunas = ["postId", "id", "name", "email", "body"] #define as colunas do csv
        writer = csv.DictWriter(arquivo, fieldnames=colunas)
        writer.writeheader() #escreve o cabeçalho do csv
        writer.writerows(comments) #escreve as linhas do csv com os dados do json
        
        df = pd.read_csv('comments.csv') #lê o arquivo csv com pandas
        df = df.sort_values(by=['postId', 'id']) #ordena o arquivo csv pelas colunas postId e id
        df.to_csv('comments_organizado.csv', index=False)

    print("==============================================")
    print("======= arquivo csv criado com sucesso =======")
    print("==============================================")

except UnicodeDecodeError:
    print("Erro: problema na codificação do arquivo")