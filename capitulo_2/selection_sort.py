'''
Ordena um Arrey de inteiro do menor para o manior
'''

def buscaMenor(arr):
    menor = arr[0]
    menor_indice = 0

    for i in range(1, len(arr)):
    # Compara todos os elementos do array até achar o menor
        if arr[i] < menor:
            menor = arr[i]
            menor_indice = i

    return menor_indice # Retorna a posição do menor elemento

def ordenacaoporSelecao(arr):
    novoArr = []

    for _ in range(len(arr)):
        menor = buscaMenor(arr)
        novoArr.append(arr.pop(menor))

    return novoArr # [2, 3, 5, 6, 10]

print(ordenacaoporSelecao([5, 3, 6, 2, 10]))