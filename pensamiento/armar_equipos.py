def get_ints():
    return list(map(int, input().split()))


equipos = get_ints()


# this problems consist of the NP-Complete problem called "Partition problem"
# it consists in partition n task intwo two subsets S_1 and S_2 such that the sum
# of the number is S_1 and S_2 are equals. In this case we want to minimize the differnce
# betwen both since there is no guarante that both sums are equals
# Ref : (partition problem)[https://en.wikipedia.org/wiki/Partition_problem]


# Greedy approach
def armar_equipos_greedy(arr):
    sorted_arr = sorted(arr, reverse=True)
    group1, group2 = [], []

    for x in sorted_arr:
        if sum(group1) < sum(group2):
            group1.append(x)
        else:
            group2.append(x)

    return abs(sum(group1) - sum(group2))


# 2 equipos 5 jugadores
# valor = suma de las habilidade de los jugadores
# objetivos minimizar la diferencia entre los valores de cada equipo


# Takes o(2^n . n), we enumerate all subsets, sum each subset
# works well on small n
def generar_combinaciones(n, k):
    def backtrack(inicio, combinacion_actual, todas_combinaciones):
        if len(combinacion_actual) == k:
            todas_combinaciones.append(combinacion_actual[:])  # Copia de la combinación
            return

        for i in range(inicio, n):
            combinacion_actual.append(i)
            backtrack(i + 1, combinacion_actual, todas_combinaciones)
            combinacion_actual.pop()

    todas_combinaciones = []
    backtrack(0, [], todas_combinaciones)
    return todas_combinaciones


def armar_equipos(habilidades):
    combinaciones = generar_combinaciones(10, 5)
    return min(
        map(
            lambda eq1: abs(
                sum(habilidades[i] for i in eq1)
                - sum(habilidades[i] for i in range(10) if i not in eq1)
            ),
            combinaciones,
        )
    )


# For optimimality and guaranteing yielding correct results we should use Dynamic Programming.

result = armar_equipos_greedy(equipos)
print(result)
