# Cliente TCP para Monitoramento Ambiental

Projeto desenvolvido na disciplina **DCA3605 – Redes de Computadores**, da Universidade Federal do Rio Grande do Norte (UFRN).

## Sobre o projeto

O trabalho consiste no desenvolvimento de um cliente TCP em Python para comunicação com um servidor de monitoramento ambiental. O servidor disponibiliza informações de três estações, permitindo que o cliente selecione uma delas e receba continuamente dados de temperatura, umidade relativa do ar e pressão atmosférica.

A comunicação é realizada por meio de sockets TCP, utilizando um protocolo de aplicação próprio, com mensagens delimitadas por CRLF (`\r\n`).

## Funcionalidades

- Conexão TCP com o servidor;
- Consulta das estações disponíveis;
- Seleção de estação de monitoramento;
- Recepção contínua de dados;
- Identificação e organização dos ciclos de medição;
- Interpretação de temperatura, umidade e pressão atmosférica;
- Tratamento dos dados recebidos por meio de buffer;
- Encerramento do monitoramento pelo usuário.

## Tecnologias utilizadas

- Python
- Sockets
- TCP/IP
- Wireshark

## Análise de rede

O projeto também inclui a análise do tráfego TCP com Wireshark, abordando:

- Three-way handshake;
- Transmissão de mensagens entre cliente e servidor;
- Payload TCP;
- Números de sequência;
- Persistência da conexão;
- Delimitação e organização dos registros recebidos.

## Arquivos

- `teste_monitoramento.py`: código-fonte do cliente TCP.
- `Trabalho_Unidade_II_Sockets.pdf`: relatório contendo implementação, atividades realizadas, capturas e análises dos resultados.

## Contexto acadêmico

Projeto desenvolvido como atividade prática da disciplina DCA3605 – Redes de Computadores, na Universidade Federal do Rio Grande do Norte (UFRN).
