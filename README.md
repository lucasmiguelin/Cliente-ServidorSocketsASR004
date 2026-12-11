# ClientServerBasics (2.0)

Servidor de operações remotas feito a partir do exemplo da Fig. 2.3 do livro.
O cliente envia uma requisição com uma ou mais operações, o servidor executa cada uma e devolve os resultados.

## Operações

| Operação  | Exemplo          | Resultado   |
|-----------|------------------|-------------|
| `add`     | `add 10 5`       | `15.0`      |
| `sub`     | `sub 10 5`       | `5.0`       |
| `mul`     | `mul 3 4`        | `12.0`      |
| `div`     | `div 10 2`       | `5.0`       |
| `upper`   | `upper ola`      | `OLA`       |
| `reverse` | `reverse socket` | `tekcos`    |

## Como funciona

- Cada operação é escrita como `nome arg1 arg2`.
- Para chamar várias operações numa só requisição, separe-as com `;`:
  `add 10 5;mul 3 4;upper ola mundo`
- O servidor divide a requisição pelo `;`, executa cada operação na função `processa` e devolve os resultados
  na mesma ordem, também separados por `;`.
- Erros (divisão por zero, argumentos inválidos, operação desconhecida) voltam como mensagem no resultado
  daquela operação, sem afetar as outras.

## Como executar

Ajuste o `HOST` em `constCS.py` (use `127.0.0.1` para testar na mesma máquina) e rode:

```bash
python3 server.py   # terminal 1
python3 client.py   # terminal 2
```

Saída do cliente:

```
add 10 5 => 15.0
mul 3 4 => 12.0
div 10 0 => erro: divisao por zero
upper ola mundo => OLA MUNDO
reverse socket => tekcos
```
