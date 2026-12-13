# Comunicação Cliente-Servidor com Sockets TCP

Aplicação simples desenvolvida em Python para demonstrar a comunicação em rede entre dois processos (cliente e servidor) utilizando **Sockets TCP**. Projeto desenvolvido como atividade acadêmica da disciplina de Redes de Computadores.

---

## 📁 Estrutura do Projeto

```text
├── servidor.py   # Código-fonte do servidor TCP
├── cliente.py    # Código-fonte do cliente TCP
├── prints/       # Pasta sugerida para armazenar as capturas de tela
└── README.md     # Documentação e respostas teóricas do trabalho
```

---

## 🚀 Como Executar

Certifique-se de ter o **Python 3** instalado em sua máquina. Como a comunicação utiliza o endereço de *loopback* (`127.0.0.1`), ambos os programas podem ser executados localmente em dois terminais diferentes.

1. **Inicie o servidor** (no primeiro terminal):
   ```bash
   python servidor.py
   ```
   *O terminal exibirá `Servidor aguardando conexão...` e ficará em modo de escuta.*

2. **Execute o cliente** (no segundo terminal):
   ```bash
   python cliente.py
   ```
   *O cliente se conectará ao servidor, enviará a mensagem e exibirá a resposta recebida.*

---

## 🖼️ Demonstração (Prints)

> **Nota:** Após salvar os prints da execução na pasta `prints/` do repositório, substitua os nomes abaixo pelos nomes reais dos seus arquivos de imagem.

### Execução do Servidor e Cliente
![Demonstração da comunicação TCP](prints/execucao.png)

---

## 📝 Questões Teóricas

### a) Qual protocolo da camada de transporte foi utilizado? Explique sua função.
Foi utilizado o protocolo **TCP** (*Transmission Control Protocol*). Sua função é estabelecer uma comunicação confiável e orientada à conexão entre duas aplicações na rede, garantindo que todos os pacotes de dados cheguem ao destino sem perdas, sem duplicação e na ordem exata em que foram enviados.

### b) Em qual camada da arquitetura TCP/IP o protocolo TCP está localizado?
O protocolo TCP está localizado na **Camada de Transporte** (também conhecida como Camada Host-a-Host).

### c) Qual é a função do endereço IP utilizado na comunicação?
O endereço IP tem a função de **identificar e localizar o dispositivo (host)** específico dentro da rede de computadores para que os pacotes sejam roteados corretamente até a máquina de destino. Neste projeto, o endereço `127.0.0.1` (*localhost*) aponta para a própria máquina local.

### d) Qual é a função da porta utilizada pelo socket?
Enquanto o endereço IP identifica o computador na rede, a porta (neste caso, a porta `5000`) tem a função de **identificar qual aplicação, processo ou serviço específico** dentro daquele dispositivo deve receber e processar os dados que chegam pela rede.

---

## 🔍 Explicação dos Termos e Funções do Código

* **`AF_INET`**: Especifica a família de endereços utilizada pelo socket; indica o uso do protocolo **IPv4**.
* **`SOCK_STREAM`**: Define o tipo do socket como um fluxo contínuo e confiável de bytes, o que configura o uso do protocolo **TCP**.
* **`bind()`**: Associa (vincula) o socket criado no servidor a um endereço IP e a um número de porta específicos no sistema operacional.
* **`listen()`**: Coloca o socket do servidor em modo passivo (escuta), deixando-o pronto para aguardar solicitações de conexão de clientes.
* **`accept()`**: Bloqueia a execução do servidor até que um cliente solicite conexão; ao aceitar, retorna um novo objeto de socket exclusivo para a comunicação com aquele cliente (`conexao`) e o endereço de origem (`endereco`).
* **`send()`**: Envia dados (convertidos em bytes por meio do método `.encode()`) através do socket conectado para a outra extremidade da comunicação.
* **`recv()`**: Aguarda e recebe os dados enviados pela outra ponta da conexão, lendo até a quantidade máxima de bytes informada no parâmetro (ex.: `1024` bytes), que posteriormente são convertidos de volta para texto com `.decode()`.
