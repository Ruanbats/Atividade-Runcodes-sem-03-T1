print("Por favor, insira a quantidade de fatias de pizza:")
Fatias_de_pizza = int(input())
print("Insira agora a quantidade de pessoas que vão dividir a pizza:")
Amigos = int(input())
fatias = (Fatias_de_pizza // Amigos)
print("Seram", fatias, "fatia(as) de pizza por pessoa.")
print("E sobrará", Fatias_de_pizza % Amigos, "fatia(as).")

