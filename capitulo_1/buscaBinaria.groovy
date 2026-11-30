def Integer buscabinaria(ArrayList<Integer> lista, Integer elm) {
    def baixo = 0
    def alto = lista.size() - 1

    while (baixo <= alto) {
        def meio = (baixo + alto).intdiv(2)
        def chute = lista[meio]

        if (chute == elm) {
            return meio
        } else if (chute < elm) {
            baixo = meio + 1
        } else {
            alto = meio - 1
        }
    }

    return null
}

println buscabinaria([1, 2, 3, 5, 7], 3)
println buscabinaria([1, 2, 3, 5, 7], 9)
