def calcular_hora_extra_120(salario_mensal, carga_horaria_mensal, horas_extras):
    """
    Calcula o valor total das horas extras com adicional de 120%.

    Argumentos:
        salario_mensal (float): O salário bruto mensal do funcionário.
        carga_horaria_mensal (int): A carga horária total de trabalho no mês (ex: 220 horas).
        horas_extras (float): O número de horas extras trabalhadas.

    Retorna:
        float: O valor total a receber pelas horas extras.
    """
    # 1. Calcular o valor da hora normal
    valor_hora_normal = salario_mensal / carga_horaria_mensal

    # 2. Definir o multiplicador para 120% de adicional
    # O valor da hora extra será o valor normal + 120% do valor normal (1 + 1.2 = 2.2)
    multiplicador_extra = 2.2

    # 3. Calcular o valor de cada hora extra (valor_hora_normal * multiplicador_extra)
    valor_hora_extra = valor_hora_normal * multiplicador_extra

    # 4. Calcular o valor total a receber pelas horas extras (valor_hora_extra * horas_extras)
    total_horas_extras = valor_hora_extra * horas_extras

    return total_horas_extras, valor_hora_extra

# Exemplo de uso:
salario = float(input("Digite o salário mensal (R$): "))
carga_horaria = int(input("Digite a carga horária mensal (ex: 220h): "))
qtd_horas_extras = float(input("Digite a quantidade de horas extras (120%) trabalhadas: "))

# Chamando a função e formatando o resultado para duas casas decimais
valor_total, valor_unidade = calcular_hora_extra_120(salario, carga_horaria, qtd_horas_extras)

print(f"\nValor da hora normal: R$ {salario / carga_horaria:.2f}")
print(f"Valor de cada hora extra (120%): R$ {valor_unidade:.2f}")
print(f"Total a receber pelas horas extras: R$ {valor_total:.2f}")

