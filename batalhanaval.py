import random
import time
import os


# --------------------------------------------------------
# LIMPAR TELA (Windows, Linux, Mac)
# --------------------------------------------------------
def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')


# --------------------------------------------------------
# CRIA TABULEIRO
# --------------------------------------------------------
def criar_tabuleiro(linhas, colunas):
    return [["." for _ in range(colunas)] for _ in range(linhas)]


# --------------------------------------------------------
# IMPRIME TABULEIRO (com índices)
# --------------------------------------------------------
def imprimir_tabuleiro(tab):
    colunas = len(tab[0])
    print("   " + " ".join(str(c) for c in range(colunas)))
    for i, linha in enumerate(tab):
        print(f"{i:2} " + " ".join(str(x) for x in linha))


# --------------------------------------------------------
# POSICIONAR EMBARCAÇÕES DO USUÁRIO
# --------------------------------------------------------
def posicionar_embarcacoes_usuario(tabuleiro, quantidade):
    linhas = len(tabuleiro)
    colunas = len(tabuleiro[0])
    contador = 0

    print("\nPosicionando seus navios no TABULEIRO REAL:")
    imprimir_tabuleiro(tabuleiro)

    while contador < quantidade:
        entrada = input(f"\nNavio {contador+1}/{quantidade} — Digite linha e coluna: ")
        partes = entrada.split()

        if len(partes) != 2 or not partes[0].isdigit() or not partes[1].isdigit():
            print("Entrada inválida! Digite dois números.")
            continue

        linha = int(partes[0])
        coluna = int(partes[1])

        if not (0 <= linha < linhas and 0 <= coluna < colunas):
            print("Coordenada fora do tabuleiro!")
            continue

        if tabuleiro[linha][coluna] != ".":
            print("Essa posição já tem navio!")
            continue

        tabuleiro[linha][coluna] = "N"
        contador += 1

        print("Navio colocado!")
        imprimir_tabuleiro(tabuleiro)


# --------------------------------------------------------
# POSICIONAR NAVIOS DO COMPUTADOR (ALEATÓRIO)
# --------------------------------------------------------
def posicionar_embarcacoes_computador(tabuleiro, quantidade):
    linhas = len(tabuleiro)
    colunas = len(tabuleiro[0])
    contador = 0

    while contador < quantidade:
        linha = random.randint(0, linhas - 1)
        coluna = random.randint(0, colunas - 1)

        if tabuleiro[linha][coluna] == ".":
            tabuleiro[linha][coluna] = "N"
            contador += 1


# --------------------------------------------------------
# ATAQUE DO JOGADOR
# --------------------------------------------------------
def ataque_jogador(tabuleiro_real, tabuleiro_visivel, navios_restantes):
    linhas = len(tabuleiro_real)
    colunas = len(tabuleiro_real[0])

    while True:
        entrada = input("Ataque! Digite linha e coluna: ")
        partes = entrada.split()

        if len(partes) != 2 or not partes[0].isdigit() or not partes[1].isdigit():
            print("Entrada inválida!")
            continue

        linha = int(partes[0])
        coluna = int(partes[1])

        if not (0 <= linha < linhas and 0 <= coluna < colunas):
            print("Coordenada fora do tabuleiro!")
            continue

        if tabuleiro_visivel[linha][coluna] != ".":
            print("Você já atacou essa posição!")
            continue

        break

    if tabuleiro_real[linha][coluna] == "N":
        print("\n💥 ACERTOU! Você atingiu um navio inimigo!")
        tabuleiro_visivel[linha][coluna] = "X"
        tabuleiro_real[linha][coluna] = "."
        print(f"Navios do computador restantes: {navios_restantes - 1}")
        return 1

    else:
        print("\n🌊 Você errou o tiro.")
        tabuleiro_visivel[linha][coluna] = "O"
        print(f"Navios do computador restantes: {navios_restantes}")
        return 0


# --------------------------------------------------------
# ATAQUE DO COMPUTADOR
# --------------------------------------------------------
def ataque_computador(tabuleiro_real, tabuleiro_visivel, navios_restantes):
    linhas = len(tabuleiro_real)
    colunas = len(tabuleiro_real[0])

    print("\n🤖 O computador está pensando...")
    time.sleep(1)

    while True:
        linha = random.randint(0, linhas - 1)
        coluna = random.randint(0, colunas - 1)

        if tabuleiro_visivel[linha][coluna] == ".":
            print(f"🧭 Computador atacou ({linha}, {coluna})")
            break

    if tabuleiro_real[linha][coluna] == "N":
        print("💥 O computador acertou seu navio!")
        tabuleiro_visivel[linha][coluna] = "X"
        tabuleiro_real[linha][coluna] = "."
        print(f"Seus navios restantes: {navios_restantes - 1}")
        return 1

    else:
        print("🌊 O computador errou.")
        tabuleiro_visivel[linha][coluna] = "O"
        print(f"Seus navios restantes: {navios_restantes}")
        return 0


# --------------------------------------------------------
# MAIN
# --------------------------------------------------------
def main():
    limpar_tela()
    print("====================================")
    print("     🚢 BEM-VINDO AO BATALHA NAVAL 🚢")
    print("====================================")
    time.sleep(2)

    linhas = 5
    colunas = 10
    navios = 5

    tab_jogador_real = criar_tabuleiro(linhas, colunas)
    tab_jogador_visivel = criar_tabuleiro(linhas, colunas)

    tab_comp_real = criar_tabuleiro(linhas, colunas)
    tab_comp_visivel = criar_tabuleiro(linhas, colunas)

    print("\nTABULEIRO DO JOGADOR:")
    imprimir_tabuleiro(tab_jogador_real)

    posicionar_embarcacoes_usuario(tab_jogador_real, navios)
    posicionar_embarcacoes_computador(tab_comp_real, navios)

    # EXIBIÇÃO OBRIGATÓRIA APÓS POSICIONAMENTO
    limpar_tela()
    print("Tabuleiro visível do jogador (onde o computador atacará):")
    imprimir_tabuleiro(tab_jogador_visivel)
    print("\nTabuleiro visível do computador (onde você atacará):")
    imprimir_tabuleiro(tab_comp_visivel)
    print(f"\nQuantidade de embarcações — Você: {navios} | Computador: {navios}")
    time.sleep(2)

    navios_jogador = navios
    navios_comp = navios

    print("\n===== INÍCIO DO JOGO =====\n")
    time.sleep(1.5)

    while True:
        limpar_tela()

        print("\nSeu tabuleiro de ataques (visão do computador):")
        imprimir_tabuleiro(tab_comp_visivel)

        print("\nSeu tabuleiro (onde o computador atacou):")
        imprimir_tabuleiro(tab_jogador_visivel)

        print(f"\nNavios restantes — Você: {navios_jogador} | Computador: {navios_comp}")

        destruiu = ataque_jogador(tab_comp_real, tab_comp_visivel, navios_comp)
        navios_comp -= destruiu
        time.sleep(2)

        if navios_comp == 0:
            limpar_tela()
            print("\n🎉 VOCÊ VENCEU! Parabéns! 🎉")
            print("\nTrabalho feito por: Isaque")
            print("Obrigado por jogar!")
            return

        limpar_tela()
        print("\n==============================")
        print("🎯 AGORA É A VEZ DO COMPUTADOR")
        print("==============================")
        time.sleep(1.5)

        destruiu = ataque_computador(tab_jogador_real, tab_jogador_visivel, navios_jogador)
        navios_jogador -= destruiu
        time.sleep(2)

        if navios_jogador == 0:
            limpar_tela()
            print("\n💥 O COMPUTADOR VENCEU! 💥")
            print("\nTrabalho feito por: Isaque")
            print("Obrigado por jogar!")
            return


# --------------------------------------------------------
# EXECUTAR O JOGO
# --------------------------------------------------------
main()
