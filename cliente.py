import socket

# 1. Criar o socket TCP
cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

IP = "127.0.0.1"
PORTA = 5000

# 2. Conectar ao servidor
cliente.connect((IP, PORTA))

# 3. Enviar uma mensagem personalizada ao servidor
mensagem = "Olá! Testando a conexão do trabalho de Redes de Computadores."
cliente.send(mensagem.encode("utf-8"))

# 4. Receber a resposta do servidor
resposta = cliente.recv(1024).decode("utf-8")

# 5. Exibir a resposta recebida
print("Resposta do servidor:", resposta)

# 6. Encerrar a conexão
cliente.close()