cadeia = input("Digite uma cadeia contendo apenas 0 e 1: ")
q0 = cadeia [-1]

for i in cadeia:
    if i != "0" and i != "1":
        print("Essa cadeia não possui apenas 0 e 1")

    else:
        if q0 == "1":
          print(f"Cadeia: {cadeia} termina com 1 e respeita as regras determinadas")
        
        break