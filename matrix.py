from LS_Lib.solver import LSSolver

if __name__ == "__main__":  
    matrix = [
        [1, 1, 2, 9],
        [2, 4, -3, 1],
        [3, 6, -5, 0]
    ]

    lss = LSSolver(matrix)
    #lss.print_matrix()
    # mc = lss.coef_matrix()
    # lss.print_matrix(mc)
    frob = lss.frobenius_norm()
    print(frob)