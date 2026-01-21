# pip install sqlalchemy pymysql

from sqlalchemy import create_engine, text

#Variveis de comexão

host = 'localhost'
user = 'root'
password = ''
database = 'exemplo_vendas_aula01'

engine = create_engine(f'mysql+pymysql://{user}:{password}@{host}/{database}')

query = 'SELECT * FROM vendas WHERE valor > 1000'

# Estabelecendo a conexão

with engine.connect() as conexao:
    resultados =  conexao.execute(text(query))
     

print(resultados)
for item in  resultados:
    print (f'produto: {item[0]}, data venda: {item[1]}, Categoria: {item[2]}, Loja: {item[3]}, Valor: {item[4]}, Quantidade: {item[5]}')