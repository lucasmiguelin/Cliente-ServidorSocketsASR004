from socket  import *
from constCS import * #-

def processa(comando):
  partes = comando.split()          # ex.: "add 2 3" -> ["add", "2", "3"]
  op, args = partes[0], partes[1:]
  try:
    if op == 'add':     return str(float(args[0]) + float(args[1]))
    if op == 'sub':     return str(float(args[0]) - float(args[1]))
    if op == 'mul':     return str(float(args[0]) * float(args[1]))
    if op == 'div':     return str(float(args[0]) / float(args[1]))
    if op == 'upper':   return ' '.join(args).upper()
    if op == 'reverse': return ' '.join(args)[::-1]
    return 'operacao desconhecida'
  except ZeroDivisionError:
    return 'erro: divisao por zero'
  except (IndexError, ValueError):
    return 'erro: argumentos invalidos'

s = socket(AF_INET, SOCK_STREAM)
s.bind((HOST, PORT))  #-
s.listen(1)           #-
(conn, addr) = s.accept()  # returns new socket and addr. client
while True:                # forever
  data = conn.recv(1024)   # receive data from client
  if not data: break       # stop if client stopped
  requisicao = bytes.decode(data)
  print('Recebido:', requisicao)
  comandos = requisicao.split(';')                    # varias operacoes por requisicao
  resultados = [processa(c) for c in comandos if c.strip()]
  conn.send(str.encode(';'.join(resultados)))         # devolve os resultados separados por ';'
conn.close()               # close the connection
