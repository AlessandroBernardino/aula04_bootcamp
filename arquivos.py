import csv

caminho_arquivo: str = "exemplo.csv"

arquivo_csv: list = []
#utilizamos o with para fechar o arquivo após usarmos
#para abrir o carquivo a gente passa o caminho, o mode que será read, e o encoding que será o formato
#chamamos o arquivo de as e utilizamos o método DictReader, que cria um objeto, agora eu preciso percorrer por esse objetivo e armazenar em uma lista para ler o arquivo.
with open(file=caminho_arquivo,mode="r",encoding='utf-8') as arquivo:
  leitor_csv = csv.DictReader(arquivo)
  print(leitor_csv)
  for linha in leitor_csv:
    arquivo_csv.append(linha)
    
  print(arquivo_csv)