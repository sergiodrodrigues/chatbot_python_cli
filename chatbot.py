# Feito por sergiodrodrigues

import json
import random
import string
from pathlib import Path

FICHEIRO = Path("respostas.json")

# Respostas escritas à mão para dar um início mais natural à conversa.

RESPOSTAS_INICIAIS = {
    "ola": [
        "Olá! Que bom ter-te por aqui.",
        "Olá! Em que posso ajudar?",
    ],
    "como estas": [
        "Oi, tudo bem?",
        "Tudo a postos por aqui! O que tens em mente?",
    ],
    "quem es": [
        "Sou um chatbot simples, feito em Python. Ainda estou a aprender!",
    ],
    "obrigado": [
        "De nada! Ainda bem que pude ajudar.",
        "Ora essa!",
    ],
}


def normalizar(texto):
    texto = texto.casefold().strip()
    return texto.translate(str.maketrans("", "", string.punctuation))


def carregar_respostas():
    if FICHEIRO.exists():
        try:
            with FICHEIRO.open("r", encoding="utf-8") as ficheiro:
                return json.load(ficheiro)
        except json.JSONDecodeError:
            print("Não consegui ler o ficheiro de respostas; vou começar de novo.")
    return {}


def guardar_respostas(respostas):
    with FICHEIRO.open("w", encoding="utf-8") as ficheiro:
        json.dump(respostas, ficheiro, ensure_ascii=False, indent=2)


respostas = RESPOSTAS_INICIAIS | carregar_respostas()

print("Chatbot: Olá! Escreve /adicionar para me ensinares algo ou /sair para terminar.")

while True:
    pergunta = input("Tu: ").strip()
    chave = normalizar(pergunta)

    if chave == "sair":
        print("Chatbot: Até à próxima. Foi bom conversar contigo!")
        break

    if chave == "adicionar":
        nova_pergunta = input("Chatbot: Que pergunta devo aprender? ").strip()
        nova_resposta = input("Chatbot: E o que devo responder? ").strip()

        respostas[normalizar(nova_pergunta)] = nova_resposta
        guardar_respostas(respostas)
        print("Chatbot: Boa, vou guardar isso para a próxima conversa.")
        continue

    resposta = respostas.get(chave)

    if resposta:
        if isinstance(resposta, list):
            resposta = random.choice(resposta)
        print(f"Chatbot: {resposta}")
    else:
        print("Chatbot: Ainda não sei responder a isso. Podes ensinar-me com /adicionar.")
