import random
import json
import os

ARQUIVO_PONTOS = "score.json"


def jogar():
    print("*********************************")
    print("Bem vindo ao jogo de Adivinhação!")
    print("*********************************")

    numero_secreto = random.randint(1, 100)
    total_de_tentativas = 0
    pontos = 1000

    print("Escolha o nível de dificuldade:")
    print("(1) Fácil (2) Médio (3) Difícil")

    try:
        nivel = int(input("Defina o nível: "))
    except ValueError:
        print("Entrada inválida. Nível definido como Difícil.")
        nivel = 3

    if nivel == 1:
        total_de_tentativas = 20
    elif nivel == 2:
        total_de_tentativas = 10
    else:
        total_de_tentativas = 5

    for rodada in range(1, total_de_tentativas + 1):
        print(f"Tentativa {rodada} de {total_de_tentativas}")
        chute_str = input("Digite um número entre 1 e 100: ")
        print("Você digitou ", chute_str)
        try:
            chute = int(chute_str)
        except ValueError:
            print("Entrada inválida. Digite um número inteiro.")
            continue

        if chute < 1 or chute > 100:
            print("Você deve digitar um número entre 1 e 100!")
            continue

        acertou = chute == numero_secreto
        maior = chute > numero_secreto
        menor = chute < numero_secreto

        if acertou:
            print(f"Parabéns! Você acertou o número secreto {numero_secreto}!")
            print(f"Você fez {pontos} pontos.")
            print(f"Você acertou em {rodada} tentativas!")
            return pontos
        else:
            if maior:
                print("Seu chute foi maior do que o número secreto.")
            elif menor:
                print("Seu chute foi menor do que o número secreto.")
            pontos_perdidos = abs(numero_secreto - chute)
            pontos -= pontos_perdidos

    print("Você não acertou dessa vez. Fim da partida.")
    return 0


def carregar_pontos_totais(caminho=ARQUIVO_PONTOS):
    if not os.path.exists(caminho):
        return 0
    try:
        with open(caminho, "r", encoding="utf-8") as f:
            data = json.load(f)
            return int(data.get("pontos_totais", 0))
    except Exception:
        return 0


def salvar_pontos_totais(pontos, caminho=ARQUIVO_PONTOS):
    try:
        with open(caminho, "w", encoding="utf-8") as f:
            json.dump({"pontos_totais": pontos}, f)
    except Exception:
        print("Aviso: não foi possível salvar os pontos no arquivo.")


def principal():
    pontos_totais = carregar_pontos_totais()
    print(f"Pontos totais salvos: {pontos_totais}")

    while True:
        pontos = jogar()
        pontos_totais += pontos
        salvar_pontos_totais(pontos_totais)
        print(f"Pontos acumulados: {pontos_totais}")

        escolha = input("Deseja jogar novamente? (s/n): ").strip().lower()
        if escolha not in ("s", "sim"):
            break

    print("Obrigado por jogar!")
    print(f"Pontos totais finais: {pontos_totais}")
    input("Pressione Enter para sair...")


if __name__ == "__main__":
    principal()
    