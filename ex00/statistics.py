from typing import Any
"""The `typing` module is used to document and clarify code, improving 
readability, documentation, and maintainability without affecting execution.
It facilitates error detection using tools like mypy. We import `Any` from 
`typing` to indicate that `args` and `kwargs` can contain any type of value.
We use it here because: `args` can contain anything, and `kwargs` can have any
type of value."""


def ft_statistics(*args: Any, **kwargs: Any) -> None:
    """Calculate statistical measures: mean, median, quartile,
    standard deviation and variance, based on the provided  arguments.
    It supports keyword arguments to request specific statistical
    measures for printing.
    Parameters:
    *args (Any): Variable number of positional arguments
    representing values for calculations.
    **kwargs (Any): Keyword arguments indicating the
    requested statistical measures for printing.
    Returns:
    None: The function doesn't return any value,
    only prints the requested statistical measures.
    """
    try:
        # Convertimos args (es una tupla) en lista de números llamada "datos"
        datos = list(args)
        if not datos and kwargs:
            # Si no hay datos numéricos pero sí kwargs (operaciones a realizar)
            raise ValueError
        n = len(datos)
        datos_ordenados = sorted(datos)
        
       # Funciones internas para cálculos:
        def mean() -> float:
            """Media aritmética"""
            return sum(datos) / n

        def median(lista: list[float] = datos_ordenados) -> float:
            """ Mediana: valor central de los números ordenados. Si n es par
            el promedio de los dos centrales y si es impar el número medio"""
            m = len(lista)
            mitad = m // 2  # mitad es el índice central
            if m % 2 == 0:
                return (lista[mitad - 1] + lista[mitad]) / 2
            else:
                return lista[mitad]

        def quartile() -> list[float]:
            """Cuartos: q1--> 25%, q2-->50%, q3-->75%.Sólo  pide q1 y q3.
            La func devuelve una lista con dos floats:q1 y q3"""
            q1 = datos_ordenados[int(n * 0.25)]
            q3 = datos_ordenados[int(n * 0.75)]
            return [float(q1), float(q3)]

        def variance() -> float:
            """Varianza: promedio del cuadrado de la diferencia
            entre cada número y la media (fórmula)"""
            m = mean()
            return sum((x - m) ** 2 for x in datos) / n

        def std():
            """Desviación estándar es la raíz cuadrada de la varianza"""
            return variance() ** 0.5

        # Procesamos kwargs.
        for _, valor in kwargs.items():
            
            if valor == "mean":
                print(f"mean : {mean()}")
            elif valor == "median":
                print(f"median : {median()}")
            elif valor == "quartile":
                q = quartile()
                print(f"quartile : [{q[0]}, {q[1]}]")
            elif valor == "var":
                print(f"var : {variance()}")
            elif valor == "std":
                print(f"std : {std()}")
            else:
                return

    except Exception:
        # Si no hay datos,cada kwarg produce ERROR
        for _ in kwargs:
            print("ERROR")
