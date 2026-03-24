#2.1
import numpy as np

def product(M,N):
    return np.dot(M, N)
    
     A = np.array([[1, 3],
                 [2,-1]])
              
     B = np.array([[2, 1],
                  [1, 4]])


result = product(A, B)

print("MA Tran A:\n",A)
print("MA Tran B:\n",B)
print("KET QUA A * B:\n",result)
#2.2
import numpy as np

def product(M,N):
    return np.dot(M, N)
    
     A = np.array([[1, 3],
                 [2,-1]])
              
     B = np.array([[2, 1],
                  [1, 4]])


result = product(A, B)

print("MA Tran A:\n",A)
print("MA Tran B:\n",B)
print("KET QUA A * B:\n",result)
#3.1
def get_knight_moves(pos, rows, cols):
    i, j = pos
    moves = [
        (i-2, j-1), (i-2, j+1),
        (i-1, j-2), (i-1, j+2),
        (i+1, j-2), (i+1, j+2),
        (i+2, j-1), (i+2, j+1)
    ]
    return [(r, c) for r, c in moves if 0 <= r < rows and 0 <= c < cols]


rows, cols = 8, 8
pos = (1, 1)
print(get_knight_moves(pos, rows, cols))
#3.2
def find_min_knight_pair(A):
    rows = len(A)
    cols = len(A[0])
    min_sum = float('inf')
    best_pair = None
    
    for i in range(rows):
        for j in range(cols):
            moves = [
                (i+1, j+2), (i+1, j-2),
                (i+2, j+1), (i+2, j-1)
            ]
            
            for r, c in moves:
                if 0 <= r < rows and 0 <= c < cols:
                    current_sum = A[i][j] + A[r][c]
                    if current_sum < min_sum:
                        min_sum = current_sum
                        best_pair = ((i, j), (r, c))
                        
    return best_pair, min_sum

A = [
    [10, 20, 30, 40],
    [5,  1,  15, 50],
    [10, 8,  6,  4],
    [2,  12, 11, 9]
]

pair, total = find_min_knight_pair(A)
print(f"Cặp vị trí: {pair}")
print(f"Tổng nhỏ nhất: {total}")