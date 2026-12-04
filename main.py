import numpy as np
import os
import time
import random

MATRIX_ROWS = 20
MATRIX_COLS = 20
SLEEP_TIME = 0.1
GENERATIONS = 200

matrix = np.zeros((MATRIX_ROWS, MATRIX_COLS))

def initialize_matrix():
    global matrix
    for i in range(MATRIX_ROWS):
        for j in range(MATRIX_COLS):
            matrix[i, j] = random.choice([0, 1])

def count_neighbors(matrix, row, col):
    return int(
                matrix[row-1,col-1]*(row-1 >= 0 and col-1 >= 0)+
                matrix[row-1,col]*(row-1 >= 0)+
                matrix[row-1,min(MATRIX_COLS-1,col+1)]*(row-1 >= 0 and col+1 < MATRIX_COLS)+
                matrix[row,col-1]*(col-1 >= 0)+
                matrix[row,min(MATRIX_COLS-1,col+1)]*(col+1 < MATRIX_COLS)+
                matrix[min(MATRIX_ROWS-1,row+1),col-1]*(row+1 < MATRIX_ROWS and col-1 >= 0)+
                matrix[min(MATRIX_ROWS-1,row+1),col]*(row+1 < MATRIX_ROWS)+
                matrix[min(MATRIX_ROWS-1,row+1),min(MATRIX_COLS-1,col+1)]*(row+1 < MATRIX_ROWS and col+1 < MATRIX_COLS)
            )

def update_matrix():
    global matrix
    new_matrix = np.copy(matrix)
    for i in range(MATRIX_ROWS):
        for j in range(MATRIX_COLS):
            total = count_neighbors(matrix, i, j)

            if matrix[i, j] == 1:
                if (total < 2) or (total > 3):
                    new_matrix[i, j] = 0
            else:
                if total == 3:
                    new_matrix[i, j] = 1
    matrix = new_matrix

def print_matrix(matrix):
    for row in matrix:
        for cell in row:
            print('#' if cell == 1 else '.', end='')
        print()

def main():
    initialize_matrix()
    try:
        for i in range(GENERATIONS):
            os.system('cls' if os.name == 'nt' else 'clear')
            print("Generation:", i+1)
            print_matrix(matrix)
            update_matrix()
            time.sleep(SLEEP_TIME)
    except KeyboardInterrupt:
        print("Stopping")

if __name__ == "__main__":
    main()
