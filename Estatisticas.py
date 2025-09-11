import pandas as pd 
from API import df
import time
#estatisticas 
inicio = time.time()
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
email_mais_frequente = df['email'].idxmax()
#max da a quantidade de vezes que o email mais aparece
freq_max = emails_unicos.max()
#a diferença entre idxmax e max é que o idxmax retorna o valor
#max retorna a quantidade de vezes que o valor aparece

print("\n========= ESTATÍSTICAS =========\n")
print("Comentários por Post ID:")
print(quantidade_postId.to_string()) 
print("\n-------------------------------")
print("Emails únicos (aparecem 1 vez):", len(emails_unicos))
print(f"Email mais frequente: {email_mais_frequente}")
print("\n===============================\n")

final = time.time()
print("Tempo de execução: {} segundos para gerar estatísticas".format(final - inicio))