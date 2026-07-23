import random

palavras = [
    "python",
    "computador",
    "programacao",
    "internet",
    "teclado",
    "monitor",
    "github",
    "faculdade",
    "algoritmo",
    "desenvolvimento"
]

palavra = random.choice(palavras)

letras_descobertas = ["_"] * len(palavra)
letras_usadas = []
tentativas = 6

print("=" * 35)
print("         JOGO DA FORCA")
print("=" * 35)

while tentativas > 0:

    print("\nPalavra:", " ".join(letras_descobertas))
    print("Letras usadas:", " ".join(letras_usadas))
    print(f"Tentativas restantes: {tentativas}")

    letra = input("\nDigite uma letra: ").lower()

    if len(letra) != 1 or not letra.isalpha():
        print("Digite apenas uma letra.")
        continue

    if letra in letras_usadas:
        print("Você já tentou essa letra.")
        continue

    letras_usadas.append(letra)

    if letra in palavra:

        for i in range(len(palavra)):
            if palavra[i] == letra:
                letras_descobertas[i] = letra

        print("Boa! Você acertou uma letra.")

    else:
        tentativas -= 1
        print("Essa letra não existe na palavra.")

    if "_" not in letras_descobertas:
        print("\nParabéns!")
        print("A palavra era:", palavra)
        break

if "_" in letras_descobertas:
    print("\nVocê perdeu!")
    print("A palavra era:", palavra)