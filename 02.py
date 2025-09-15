print("Insira a distância até um planeta em quilômetros que você deseja viajar:")
Distância = float(input().strip("quilômetros, km"))
print("Insira agora a velocidade em km/h da nave:")
velocidade = float(input().strip("km/h"))
total = (Distância // velocidade)
dias = (total // 24)
Horas = total%24
print (f"A viagem levará {int(dias)} dia(as) e {int(Horas)} hora(as)")



