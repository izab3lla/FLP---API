import pandas as pd 
from API import df
import time
#estatisticas 
inicio = time.time()

#quantidade de comentarios por postId
#value counts conta a quantidade de vezes que cada valor aparece na coluna
quantidade_postId = df['postId'].value_counts()

#post com mais comentarios
post_mais_coments = quantidade_postId.idxmax()
qtd_post_mais = quantidade_postId.max()

#post com menos comentarios
post_menos = quantidade_postId.idxmin()
qtd_post_menos = quantidade_postId.min()

#contas de emails que so aparecem uma vez
emails_unicos = df['email'].value_counts()
#filtragem dos emails que aparecem apenas uma vez
#count conta a quantidade de emails que so aparecem uma vez
emails_que_aparecem_uma_vez = emails_unicos[emails_unicos == 1].count()

#numero de emails distintos
emails_distintos = df['email'].nunique()

#contas de email que mais aparece
#idxmax retorna o email que mais aparece no arquivo
email_mais_frequente = emails_unicos.idxmax()
#max da a quantidade de vezes que o email mais aparece
freq_max = emails_unicos.max()
#a diferença entre idxmax e max é que o idxmax retorna o valor
#max retorna a quantidade de vezes que o valor aparece

print("\n========= ESTATÍSTICAS =========\n")
print("Comentários por PostID:")
print(quantidade_postId.to_string()) 
print("\n-------------------------------")
print("Emails únicos (aparecem 1 vez):", emails_que_aparecem_uma_vez)
print("Total de emails distintos:", emails_distintos)
print(f"Email mais frequente: {email_mais_frequente}")
print(f"postId com mais comentários: PostId:{post_mais_coments} - {qtd_post_mais} comentários")
print(f"postId com menos comentários: PostId: {post_menos} - {qtd_post_menos} comentários")
print("\n-------------------------------")

final = time.time()
print("Tempo de execução: {:.2f} segundos para gerar estatísticas".format(final - inicio))