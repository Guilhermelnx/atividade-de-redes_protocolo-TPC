import socket

# 1. Criar o socket TCP
servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# 2. Definir endereço IP e porta
IP = "127.0.0.1"
PORTA = 5000

# 3. Associar o socket ao endereço e à porta
servidor.bind((IP, PORTA))

# 4. Colocar o servidor em modo de espera
servidor.listen()
print("Servidor aguardando conexão...")

# 5. Aceitar a conexão do cliente
conexao, endereco = servidor.accept()
print("Cliente conectado:", endereco)

# 6. Receber mensagem do cliente
mensagem = conexao.recv(1024).decode("utf-8")
print("Mensagem recebida:", mensagem)

# 7. Enviar uma resposta personalizada ao cliente
resposta = "Servidor ativo! Sua mensagem foi processada via protocolo TCP."
conexao.send(resposta.encode("utf-8"))

# 8. Encerrar a conexão
conexao.close()
servidor.close()