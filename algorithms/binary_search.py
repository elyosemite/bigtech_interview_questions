# For Order array
def BinarySearch(arr, x):
    left, right = 0, len(arr) - 1 # O(1)

    """
    Depende de quantas iterações teremos aqui no while
    Já adianto que esse comportamento será logaritmico.

    - Seja k o número de iterações
    - Depois de k iterações: n / 2^k

    Para a primeira  iteração, o tamanho do array n é cortado em n/2
    Para a segunda   iteração, o tamanho do array n é cortado em n/4
    Para a terceira  iteração, o tamanho do array n é cortado em n/8
    Para a quarta    iteração, o tamanho do array n é cortado em n/16

    Para a n-ésima iteração, o tamanho do array n é cortado em n/2^k.

    O loop para quando o intervalor chega ao tamanho < 1 (isto é, quando já não há
    elementos para chegar). Então queremos o menor k tal que
    """
    while left <= right:          # O(1)

        # Esta é válvula de escape que faz com que
        # o loop while anda em passos logarítmicos.
        # Pois ele sempre quebra o array pela metade.
        mid = (left+right) // 2   # O(1)

        if arr[mid] == x:         # O(1)
            return mid            # O(1)
        elif arr[mid] < x:        # O(1)
            left = mid + 1        # O(1)
        else:                     # O(1)
            right =  mid - 1      # O(1)
    return -1                     # O(1)
