'''
Implementação de um algoritmo de ordenação, que faz a ordenação no momento que encontra a condição.
'''

def sort(arr):

    for i in range(len(arr)):
        for j in range(i+1, len(arr)):
            if arr[j] < arr[i]:
                temp = arr[i]
                arr[i] = arr[j]
                arr[j] = temp

    return arr

print(sort([5, 2, 6, 3]))