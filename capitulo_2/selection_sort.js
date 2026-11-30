function ordenacaoPorSelecao(arr) {
    let novoArr = []
    const tamanhoArr = arr.length

    for (let i = 0; i < tamanhoArr; i++) {
        let menor = arr[0]
        let menor_indice = 0

        for (let j = 1; j < arr.length; j++) {
            if (arr[j] < menor) {
                menor = arr[j]
                menor_indice = j
            }
        }
        
        novoArr.push(menor)
        arr.splice(menor_indice, 1)
    }

    return novoArr
}

console.log(ordenacaoPorSelecao([5, 3, 6, 2, 10]))
console.log(ordenacaoPorSelecao([5, 3, 6, 1, 2, 10, 8]))