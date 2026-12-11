from socket  import *
from constCS import * #-

s = socket(AF_INET, SOCK_STREAM)
s.connect((HOST, PORT)) # connect to server (block until accepted)

# varias operacoes na mesma requisicao, separadas por ';'
requisicao = 'add 10 5;mul 3 4;div 10 0;upper ola mundo;reverse socket'
s.send(str.encode(requisicao))  # send the request
data = s.recv(1024)     # receive the response

comandos = [c for c in requisicao.split(';') if c.strip()]
resultados = bytes.decode(data).split(';')
for c, r in zip(comandos, resultados):
  print(c, '=>', r)     # print each result
s.close()               # close the connection
