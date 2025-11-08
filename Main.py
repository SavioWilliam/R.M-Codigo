import csv

def calcular_aluguel(tipo, quartos, vagas, tem_criancas, vagas_extra=0):
    if tipo == '1':
        valor = 700
        if quartos == 2:
            valor += 200
        if vagas:
            valor += 300
        if not tem_criancas:
            valor *= 0.95  # desconto de 5%
    elif tipo == '2':
        valor = 900
        if quartos == 2:
            valor += 250
        if vagas:
            valor += 300
    elif tipo == '3':
        valor = 1200
        if vagas:
            valor += 250
            valor += vagas_extra * 60
    else:
        raise ValueError("Tipo inválido")
    return round(valor, 2)

def gerar_parcelas_contrato(valor_contrato, num_parcelas):
    parcela = round(valor_contrato / num_parcelas, 2)
    return [parcela] * num_parcelas

def gerar_csv(aluguel_mensal, parcelas_contrato):
    with open('orcamento_imobiliaria.csv', 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(['Mês', 'Aluguel Mensal', 'Parcela Contrato'])
        for mes in range(1, 13):
            parcela = parcelas_contrato[mes-1] if mes <= len(parcelas_contrato) else ''
            writer.writerow([mes, f'R$ {aluguel_mensal:.2f}', f'R$ {parcela}' if parcela else ''])

# Exemplo de uso:
tipo = input("Tipo (1 - apartamento/2 - casa/3 - estudio): ").strip().lower()
quartos = int(input("Quantidade de quartos (1 ou 2): ")) if tipo != 'estudio' else 1
vagas = input("Deseja vaga de garagem/estacionamento? (s/n): ").strip().lower() == 's'
tem_criancas = input("Possui crianças? (s/n): ").strip().lower() == 's'
vagas_extra = 0
if tipo == 'estudio' and vagas:
    vagas_extra = int(input("Quantas vagas extras além das duas inclusas? "))

aluguel_mensal = calcular_aluguel(tipo, quartos, vagas, tem_criancas, vagas_extra)
parcelas_contrato = gerar_parcelas_contrato(2000, int(input("Parcelar contrato em quantas vezes? (1-5): ")))
gerar_csv(aluguel_mensal, parcelas_contrato)

print(f"Aluguel mensal: R$ {aluguel_mensal:.2f}")
print(f"Parcelas do contrato: {parcelas_contrato}")
print("Arquivo orcamento_imobiliaria.csv gerado com sucesso!")
