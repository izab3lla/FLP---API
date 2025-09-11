import requests  #biblioteca requests faz as requisiçoes pelo http
import csv
import pandas as pd #importação da biblioteca pandas 
import matplotlib.pyplot as plt #importação da biblioteca matplotlib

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
        writer.writerows(comments) 

#Aqui começo a  usar pandas para organizar o arquivo 
#bruto que foi recebido a cima

        df = pd.read_csv('comments.csv') #lê o arquivo csv com pandas
        df['name']  = df['name'].str.strip() #remove espaços em branco no início e no fim das strings
        df['email'] = df['email'].str.strip() 
        df['body']  = df['body'].str.replace('\n', ' ', regex=False).str.strip() #remove quebras de linha e espaços em branco no início e no fim das strings

        df = df.sort_values(by=['postId', 'id']) #ordena o arquivo csv pelas colunas postId e id
        df.to_csv('comments.csv', index=False) #salva o arquivo csv limpo e ordenado

#estatisticas 
    #quantidade de comentarios por postId
        #value counts conta a quantidade de vezes que cada valor aparece na coluna
        quantidade_postId = df['postId'].value_counts()

    #contas de emails que so aparecem uma vez
        emails_unicos = df['email'].value_counts()
        #filtragem dos emails que aparecem apenas uma vez
        #count conta a quantidade de emails que so aparecem uma vez
        emails_que_aparecem_uma_vez = emails_unicos[emails_unicos == 1].count()

    #contas de email que mais aparece
        #idxmax retorna o email que mais aparece no arquivo
        email_mais_frequente = df['email'].value_counts().idxmax()

       
    print("==============================================")
    print("======= arquivo csv criado com sucesso =======")
    print("==============================================")

except UnicodeDecodeError:
    print("Erro: problema na codificação do arquivo")

'''
Posso tirar como estatistica quantos emails se reperem 
quantos aparecem apenas uma vez
quantas vezes aparece o cada postid
'''