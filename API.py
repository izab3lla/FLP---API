import requests  #biblioteca requests faz as requisiçoes pelo http
import csv
import pandas as pd #importação da biblioteca pandas 

url = 'https://jsonplaceholder.typicode.com/comments' #essa api não tem key, boa para treino de manipular dados

response = requests.get(url) #faz a requisição GET para a URL fornecida
comments = response.json() 

'''posso usar pandas para organizar os arquivos, 
então vou fazer uma requisição, transformar em csv
ai sim passar pro pandas fazer a organização'''

try:
    with open('comments.csv', mode='w', newline='', encoding='utf-8') as arquivo:
        colunas = ["postId", "id", "name", "email", "body"] #define as colunas do csv
        writer = csv.DictWriter(arquivo, fieldnames=colunas) #cria o objeto writer para escrever no arquivo csv
        writer.writeheader() #escreve o cabeçalho do csv
        writer.writerows(comments) #escreve as linhas do csv com os dados do json

#Aqui começo a  usar pandas para organizar o arquivo 
#bruto que foi recebido a cima

        df = pd.read_csv('comments.csv') #lê o arquivo csv com pandas
        df['name']  = df['name'].str.strip() #remove espaços em branco no início e no fim das strings
        df['email'] = df['email'].str.strip() 
        df['body']  = df['body'].str.replace('\n', ' ', regex=False).str.strip() #remove quebras de linha e espaços em branco no início e no fim das strings

        df = df.sort_values(by=['postId', 'id']) #ordena o arquivo csv pelas colunas postId e id
        df.to_csv('comments.csv', index=False) #salva o arquivo csv sem o índice e com codificação utf-8

    print("==============================================")
    print("======= arquivo csv criado com sucesso =======")
    print("==============================================")

except UnicodeDecodeError:
    print("Erro: problema na codificação do arquivo")