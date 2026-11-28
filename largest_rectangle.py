def largestRectangle(h):
    pila = []
    area_maxima = 0
    n = len(h)

    for i in range(n + 1):
        altura_actual = h[i] if i < n else 0

        while pila and h[pila[-1]] > altura_actual:
            altura = h[pila.pop()]
            izquierda = pila[-1] if pila else -1
            ancho = i - izquierda - 1
            area_maxima = max(area_maxima, altura * ancho)

        pila.append(i)

    return area_maxima
