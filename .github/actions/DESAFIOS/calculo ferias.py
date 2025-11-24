def calcular_ferias():
    """Calcula o valor líquido a receber de férias."""

    print("--- 🏖️ Calculadora de Férias ---")

    try:
        # 1. Entrada de Dados
        salario_bruto = float(input("Digite seu salário bruto mensal (R$): "))
        dias_ferias = int(input("Quantos dias de férias serão pagos (máx. 30)? "))

        if dias_ferias < 1 or dias_ferias > 30:
            print("Erro: O número de dias de férias deve ser entre 1 e 30.")
            return

        # 2. Cálculo do Valor Bruto das Férias
        # O valor das férias é proporcional aos dias solicitados
        valor_base_ferias = (salario_bruto / 30) * dias_ferias

        # Adicional de 1/3 Constitucional
        adicional_terco = valor_base_ferias / 3

        valor_bruto_ferias = valor_base_ferias + adicional_terco

        print(f"\nValor Base das Férias ({dias_ferias} dias): R$ {valor_base_ferias:,.2f}")
        print(f"Adicional de 1/3 Constitucional: R$ {adicional_terco:,.2f}")
        print(f"Total Bruto das Férias: R$ {valor_bruto_ferias:,.2f}")

        # 3. Cálculo do INSS
        # Tabela simplificada e desatualizada do INSS (apenas para exemplo)
        if valor_bruto_ferias <= 1500:
            aliquota_inss = 0.075  # 7.5%
        elif valor_bruto_ferias <= 2500:
            aliquota_inss = 0.09  # 9%
        elif valor_bruto_ferias <= 4000:
            aliquota_inss = 0.12  # 12%
        else:
            aliquota_inss = 0.14  # 14%

        desconto_inss = valor_bruto_ferias * aliquota_inss

        # Limite máximo de desconto do INSS (teto, valor fictício e desatualizado)
        teto_inss = 800.00
        if desconto_inss > teto_inss:
            desconto_inss = teto_inss

        # Base para o IRRF (Bruto - INSS)
        base_irrf = valor_bruto_ferias - desconto_inss

        # 4. Cálculo do IRRF (Imposto de Renda Retido na Fonte)
        # Tabela simplificada e desatualizada do IRRF (apenas para exemplo)
        desconto_irrf = 0.0
        parcela_a_deduzir = 0.0

        if base_irrf <= 1903.98:
            aliquota_irrf = 0.0
        elif base_irrf <= 2826.65:
            aliquota_irrf = 0.075
            parcela_a_deduzir = 142.80
        elif base_irrf <= 3751.05:
            aliquota_irrf = 0.15
            parcela_a_deduzir = 354.80
        elif base_irrf <= 4664.68:
            aliquota_irrf = 0.225
            parcela_a_deduzir = 636.13
        else:
            aliquota_irrf = 0.275
            parcela_a_deduzir = 869.36

        if aliquota_irrf > 0:
            desconto_irrf = (base_irrf * aliquota_irrf) - parcela_a_deduzir

        # 5. Cálculo do Valor Líquido
        valor_liquido = valor_bruto_ferias - desconto_inss - desconto_irrf

        # 6. Exibição dos Resultados
        print("\n--- 📝 Resumo dos Descontos ---")
        print(f"Desconto INSS ({aliquota_inss * 100:.1f}%): R$ {desconto_inss:,.2f}")
        print(f"Desconto IRRF ({aliquota_irrf * 100:.1f}%): R$ {desconto_irrf:,.2f}")
        print("-" * 30)
        print(f"Valor Líquido a Receber: **R$ {valor_liquido:,.2f}**")
        print("-" * 30)

    except ValueError:
        print("Erro: Por favor, digite apenas números válidos para o salário e os dias.")
    except Exception as e:
        print(f"Ocorreu um erro inesperado: {e}")


# Executa a função
if __name__ == "__main__":
    calcular_ferias()