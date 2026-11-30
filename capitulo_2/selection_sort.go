package main

import "fmt"

func main() {
	fmt.Println(SelectionSort([]int{5, 3, 6, 2, 10}))
}

func SelectionSort(arr []int) []int {
	novoArr := make([]int, 0)

	for len(arr) != 0 {
		menor_elemento := arr[0]
		menor_indice := 0

		for i := 1; i < len(arr); i++ {
			if arr[i] < menor_elemento {
				menor_elemento = arr[i]
				menor_indice = i
			}
		}

		novoArr = append(novoArr, menor_elemento)
		arr = append(arr[:menor_indice], arr[menor_indice+1:]...) // Remove pelo indice

	}

	return novoArr
}
