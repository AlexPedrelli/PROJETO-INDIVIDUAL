import random

def gerar_jogo_mega_sena():
    """Gera um único jogo (6 números) aleatório e ordenado."""
    # range(1, 61) cria uma sequência de 1 a 60.
    # random.sample seleciona 6 elementos únicos dessa sequência.
    jogo = random.sample(range(1, 61), 6)
    jogo.sort() # Ordena os números para melhor visualização
    return jogo

def gerar_multiplos_jogos(quantidade_de_jogos):
    """Gera múltiplos jogos da Mega Sena."""
    print(f"Gerando {quantidade_de_jogos} jogos para a Mega da Virada:")
    for i in range(quantidade_de_jogos):
        jogo = gerar_jogo_mega_sena()
        print(f"Jogo {i+1}: {jogo}")

# Exemplo de uso:
gerar_multiplos_jogos(5) # Gera 5 jogos aleatórios
import math

def calcular_combinacoes_mega_sena():
    """Calcula o número total de combinações possíveis (aposta simples 6/60)."""
    total_de_zenas = 60
    zenas_por_aposta = 6

    # Usa a função math.comb para calcular combinações (combinação sem repetição)
    total_combinacoes = math.comb(total_de_zenas, zenas_por_aposta)

    print(f"Total de combinações possíveis para um jogo simples (6 números de 60):")
    print(f"{total_combinacoes:,}".replace(",", ".")) # Formata o número com ponto como separador de milhares

# Exemplo de uso:
calcular_combinacoes_mega_sena()
