import random

# Lista de palavras
palavras = [
    'python', 
    'forca', 
    'programacao', 
    'variavel',
    'carro',
    'caminhão',
    ]

# Escolhe palavra aleatória
palavra_secreta = random.choice(palavras)

tentativas = 6
letras_tentadas = []
acertou = False

# Desenhos da forca
forca = [
    """
     +---+
     |   |
         |
         |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
         |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
     |   |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|   |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
         |
    =========
    """,
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    =========
    """
]

print("=== JOGO DA FORCA ===")

while tentativas > 0 and not acertou:

    # Mostrar forca
    erros = 6 - tentativas
    print(forca[erros])

    # Mostrar palavra
    exibicao = ""
    for letra in palavra_secreta:
        if letra in letras_tentadas:
            exibicao += letra + " "
        else:
            exibicao += "_ "

    print("Palavra:", exibicao)
    print("Letras usadas:", letras_tentadas)
    print("Tentativas:", tentativas)

    letra = input("Digite uma letra: ").lower()

    # Validação
    if len(letra) != 1 or not letra.isalpha():
        print("Digite apenas UMA letra válida!")
        continue

    if letra in letras_tentadas:
        print("Você já tentou essa letra!")

    elif letra in palavra_secreta:
        letras_tentadas.append(letra)
        print("Acertou!")

    else:
        letras_tentadas.append(letra)
        tentativas -= 1
        print("Errou!")

    # Verificar vitória (SEM def)
    acertou = True
    for l in palavra_secreta:
        if l not in letras_tentadas:
            acertou = False

    print()

# Final
if acertou:
    print("🎉 Você venceu!")
    print("Palavra:", palavra_secreta)
else:
    print(forca[6])
    print("💀 Você perdeu!")
    print("Palavra:", palavra_secreta)