# Sistema de Avaliação Contínua
# Permita que o usuário digite notas enquanto desejar (perguntando se quer continuar).
# Ao final, exiba a média geral e quantas notas foram informadas.

nota1 = int(input("Digite a sua nota : "))
decisão = str(input("Você deseja acrescentar outra nota? : "))
contador = 0
notas = []
notas.append(nota1)

while decisão == "Sim" or "sim":
    if decisão != "sim":
        print("OK")
        break
    else:
        nota = int(input("Digite a sua nota : "))
        notas.append(nota)
        decisão = str(input("Você deseja acrescentar outra nota? : "))
        contador += 1

contador = 1 + contador  # Adicionei mais um para compesar a variável "nota1", que não faz parte do "While"
print(notas)
soma = sum(notas)
print(soma)
média = soma / contador   #   <---- cálculo da média
print(média)