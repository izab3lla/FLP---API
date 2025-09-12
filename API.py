import requests  
import csv
import pandas as pd #importação da biblioteca pandas 
import time

url = 'https://jsonplaceholder.typicode.com/comments' #essa api não tem key, boa para treino de manipular dados

response = requests.get(url) 
comments = response.json() 

'''posso usar pandas para organizar os arquivos,
então vou fazer uma requisição, transformar em csv
ai sim passar pro pandas fazer a organização'''

#biblioteca time faz a medição do tempo levado para a execução e o save dos arquivos
inicio = time.time()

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
        df.to_csv('comments.csv', index=False) #salva o arquivo csv limpo e ordenado/ to_csv salva o dataframe em um arquivo csv
   
    print("==============================================")
    print("======= arquivo csv criado com sucesso =======")
    print("==============================================\n")

except UnicodeDecodeError:
    print("Erro: problema na codificação do arquivo")

#time.time pega o tempo atual em segundos
final = time.time()
print("Tempo de execução: {:.2f} segundos".format(final - inicio)) #pega o tempo final e subtrai pelo tempo inicial para chegar ao tempo que levou
#format está sendo usado para a formatação da string e mostrar o tempo de execução

'''
Posso tirar como estatistica quantos emails se reperem 
quantos aparecem apenas uma vez
quantas vezes aparece o cada postid
'''