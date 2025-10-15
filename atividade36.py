# Sistema de Avaliação de Software
# Peça três notas (usabilidade, desempenho e segurança).
# O sistema será Aprovado se todas as notas forem ≥ 7.
# Se pelo menos uma for menor que 5, exiba “Reprovado”.
# Caso contrário, exiba “Necessita melhorias”.
usabilidade = float(input("digite a nota de usabilidade: "))
desempenho = float(input("digite a nota de desempenho: "))
segurança = float(input("digite a nota de segurança: "))

if usabilidade >= 7 and desempenho >= 7:
    print("software aprovado!")
elif usabilidade <5 or desempenho <5 or segurança <5:
    print("reprovado.")
else:
    print("necessita melhorias.")