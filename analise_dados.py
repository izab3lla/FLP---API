import matplotlib.pyplot as plt
import pandas as pd
from API import df
from Estatisticas import quantidade_postId, emails_unicos

#gera o grafico com a quantidade de comentarios por postId
quantidade_postId.head(30).plot(kind='bar', figsize=(8,4), color='pink')
#head limita a quantidade de dados que entra no grafico
#kind é o tipo de grafico
#figsize é o tamanho do grafico
#color é a cor dos graficos então da pra escolher a cor que combine com o projeto
plt.title("Quantidade de comentários por PostID")
plt.xlabel("PostID")
plt.ylabel("Quantidade")
plt.tight_layout()
plt.savefig("comentarios_por_postid.png")
plt.clf()

#gera o grafico com a quantidade de emails que aparecem apenas uma vez
mails_unicos_uma_vez = emails_unicos[emails_unicos == 1]
emails_unicos.head(10).plot(kind='bar', figsize=(8,4), color='purple')
plt.title("Emails únicos:")
plt.xlabel("Email") #pega x e y como eixos do grafico, aqui fica a escrita, tipo legenda
plt.ylabel("Quantidade")
plt.tight_layout()#ajusta o layout para não cortar nada e caber tudo
plt.savefig("emails_unicos.png") #gera a imagem com o grafico
plt.clf()#plt é a biblioteca matplotlib.pyplot responsavel por gerar graficos

#gera o grafico com os 10 emails que mais aparecem
top_emails = emails_unicos.head(10)
top_emails.plot(kind='bar', figsize=(10,5), color='lavender')
plt.title("Top 10 Emails Mais Frequentes")
plt.xlabel("Email")
plt.ylabel("Quantidade")
plt.xticks(rotation=45, ha='right')  # gira os labels p/ não ficarem amontoados
plt.tight_layout()
plt.savefig("emails_mais_frequentes.png")
plt.clf()

