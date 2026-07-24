import pandas as pd

arquivo = "vendas.xlsx"

dados = pd.read_excel(arquivo)

print("DADOS DA PLANILHA")
print(dados)

total_vendas = dados["Valor"].sum()

total_produtos = dados["Quantidade"].sum()

quantidade_clientes = dados["Cliente"].nunique()

print("\nRESUMO")
print("Total de vendas: R$", total_vendas)
print("Quantidade de produtos vendidos:", total_produtos)
print("Quantidade de clientes:", quantidade_clientes)
