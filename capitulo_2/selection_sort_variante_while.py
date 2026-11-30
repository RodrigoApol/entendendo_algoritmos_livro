'''
Variante da ordenação por seleção usando while
'''

def selection_sort(arr):
    novoArr = []

    while len(arr) != 0:
        menor_elemento = arr[0]
        for i in range(1, len(arr)):
            if arr[i] < menor_elemento:
                menor_elemento = arr[i]

        novoArr.append(menor_elemento)
        arr.remove(menor_elemento)

    return novoArr

print(selection_sort([5, 3, 6, 2, 10]))