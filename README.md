# Chatbot de perguntas e respostas

Um chatbot simples de terminal, criado em Python. Começa com algumas respostas escritas à mão e permite ensinar-lhe novas perguntas e respostas, que ficam guardadas para conversas futuras.

## Requisitos

- Python 3.9 ou superior
- Nenhuma biblioteca externa

## Instalação e execução

1. Clona ou descarrega este repositório.
2. Abre um terminal na pasta do projeto.
3. Executa:

`python` [chatbot.py](chatbot.py)
  
Em alguns sistemas, o comando pode ser:

`python3` [chatbot.py](chatbot.py)

## Como usar

- Escreve uma pergunta para conversar.

- Escreve `/adicionar` para ensinar uma pergunta e a resposta correspondente.

- Escreve `/sair` para terminar.

- As perguntas guardadas são comparadas de forma exata, sem distinguir maiúsculas de minúsculas ou pontuação. Por exemplo, 'Olá!' e 'ola' são tratadas como a mesma pergunta.

- As respostas ensinadas são guardadas em `respostas.json`, criado automaticamente, na mesma pasta do programa.

## Estrutura do projeto

```
.
├── chatbot.py
├── README.md
├── requirements.txt
└── respostas.json    # criado pelo programa quando adicionas respostas

```

## Limitações

Este é um chatbot simples baseado em respostas guardadas: não gera respostas novas nem aprende o significado das frases. Podes editar as 'RESPOSTAS_INICIAIS' no ficheiro `chatbot.py` para personalizar as respostas que vêm com o projeto.
