import itertools
from collections import Counter


# --- Definições de Classe e Funções ---

class Planta:
    """
    Representa uma planta com genótipos para dois genes:
    Gene 1 (THC): A/a; Gene 2 (Terpenos): B/b.
    """

    def __init__(self, genotipo, nome='Planta'):
        # 1. Validação (garante que a entrada está correta)
        if len(genotipo) != 4 or not genotipo.isalpha():
            raise ValueError("O genótipo deve ter exatamente 4 letras (ex: 'AaBb').")

        # 2. Separa e organiza os alelos, garantindo a ordem (ex: 'aA' vira 'Aa')
        self.g1 = "".join(sorted(genotipo[0:2].upper()))
        self.g2 = "".join(sorted(genotipo[2:4].upper()))
        self.genotipo = self.g1 + self.g2
        self.nome = nome

    def __str__(self):
        return f"{self.nome} ({self.genotipo})"

    def gerar_gametas(self):
        """ Gera os gametas pela Segregação Independente. """
        alelos_g1 = list(set(self.g1))
        alelos_g2 = list(set(self.g2))
        # Produto cartesiano (Punnett) cria todas as combinações (AB, Ab, aB, ab)
        gametas = [''.join(p) for p in itertools.product(alelos_g1, alelos_g2)]
        return gametas

    def obter_fenotipo(self):
        """ Determina o fenótipo (Alto/Baixo THC, Alta/Baixa Terpenos). """
        fenotipo = []

        # Fenótipo THC ('A' é dominante)
        fenotipo.append("Alto THC" if 'A' in self.g1 else "Baixo THC")

        # Fenótipo Terpenos ('B' é dominante)
        fenotipo.append("Alta Terpenos" if 'B' in self.g2 else "Baixa Terpenos")

        return " / ".join(fenotipo)


def realizar_cruzamento(planta1, planta2):
    """ Executa o cruzamento e calcula as proporções da prole. """
    gametas_p1 = planta1.gerar_gametas()
    gametas_p2 = planta2.gerar_gametas()

    prole_genotipos = []
    total_prole = len(gametas_p1) * len(gametas_p2)

    # Combina todos os gametas para formar a prole
    for g1 in gametas_p1:
        for g2 in gametas_p2:
            # Recombina e organiza os genótipos
            novo_g1 = "".join(sorted((g1[0], g2[0])))
            novo_g2 = "".join(sorted((g1[1], g2[1])))
            prole_genotipos.append(novo_g1 + novo_g2)

    contagem_genotipos = Counter(prole_genotipos)
    contagem_fenotipos = Counter()

    # Mapeia genótipos para fenótipos
    for genotipo, contagem in contagem_genotipos.items():
        fenotipo = Planta(genotipo).obter_fenotipo()
        contagem_fenotipos[fenotipo] += contagem

    return contagem_genotipos, contagem_fenotipos, total_prole


# --- Execução do Cruzamento Escolhido: AaBb x AaBb ---

P1_GENOTIPO = 'AaBb'
P2_GENOTIPO = 'AaBb'

print("## 🌿 Simulação de Cruzamento: AaBb x AaBb 🌿")
print("---------------------------------------------------------")
print("Genes: (A/a) = THC (Alto/Baixo); (B/b) = Terpenos (Alta/Baixa)")
print("---------------------------------------------------------")

# Criação dos objetos Planta
P1 = Planta(genotipo=P1_GENOTIPO, nome='Mãe')
P2 = Planta(genotipo=P2_GENOTIPO, nome='Pai')

# Exibe Parentais
print(f"**Parental 1 (P1):** {P1.genotipo} -> Fenótipo: {P1.obter_fenotipo()}")
print(f"**Parental 2 (P2):** {P2.genotipo} -> Fenótipo: {P2.obter_fenotipo()}")
print("---")

# Execução do Cruzamento
genotipos_f1, fenotipos_f1, total_prole = realizar_cruzamento(P1, P2)

print(f"### Resultados da Prole (F1) de {P1.genotipo} x {P2.genotipo} (Total: {total_prole} combinações)")

# Resultados Genotípicos
print("\n#### 🧬 Proporções Genotípicas:")
# A ordenação garante que o AABB venha antes de AABb, etc.
for genotipo, contagem in sorted(genotipos_f1.items()):
    proporcao = f"{contagem}/{total_prole}"
    porcentagem = (contagem / total_prole) * 100
    print(f"* **{genotipo}**: {proporcao} ({porcentagem:.1f}%)")

# Resultados Fenotípicos
print("\n#### 📊 Proporções Fenotípicas (Esperado: 9:3:3:1):")
# Ordena por contagem (do maior para o menor