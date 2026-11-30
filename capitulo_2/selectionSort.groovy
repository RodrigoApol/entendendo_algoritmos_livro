ArrayList<Integer> selectionSort(arr) {
    def novoArr = []

    while (arr.size() != 0) {
        def menor = arr[0] as Integer
        def menor_indice = 0

        arr.eachWithIndex {elm, indice -> {
            if (elm < menor) {
                menor = elm;
                menor_indice = indice
            }
        }}

        novoArr << menor
        arr.remove(menor_indice)
    }

    return novoArr;
}

println(selectionSort([5, 3, 6, 2, 10]))