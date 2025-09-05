
from math import sqrt

class LSSolver:
    def __init__(self, augMat):
        self.augMat = augMat

    def print_matrix(self, matrix=None, format_spec="7.2"):
        if matrix is None:
            matrix = self.augMat

        for row in matrix:
            for value in row:
                print(f"{value:{format_spec}f}", end=" ")
            print()  
 
    @staticmethod
    def zeros_matrix(rows, cols):
        return [[0.0 for _ in range(cols)] for _ in range(rows)]

    def coef_matrix(self):
        rows = len(self. augMat)
        cols = len(self.augMat[0])

        MC = self.zeros_matrix(rows, cols - 1)
        
        for i in range(rows):
            for j in range(cols - 1):
                MC[i][j] = self.augMat[i][j]
        
        return MC

    def frobenius_norm(self, matrix=None):
        if matrix is None:
            matrix = self.coef_matrix()
        
        total = 0.0
        for row in matrix:
            for value in row:
                total += value**2

        return sqrt(total)

    # def determinant(self):