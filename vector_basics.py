import numpy as np

# ==================================================
#  손으로 만든 2차원 좌표 
# ==================================================
A = np.array([9, 1])
#print(A)
#print(A.shape)
B = np.array([1, 9])
#print(B)
#print(B.shape)
C = np.array([1, 8])
#print(C)
#print(C.shape)
C_long = np.array([10, 80])


# ==================================================
#  두 벡터의 같은 자리끼리 곱해서 더한 값을 구하는 함수
# ==================================================
def dot_by_hand(a, b):
    total = 0
    for x, y in zip(a, b):
        total += x * y
    return total

if __name__ == "__main__":
    print(dot_by_hand(A, B))
    print(dot_by_hand(B, C))
    print(np.dot(A, B))
    print(np.dot(B, C))
    print(np.linalg.norm(A))
    print(np.linalg.norm(B))
    print(np.linalg.norm(C))
    print(np.linalg.norm(C_long))
    print(dot_by_hand(B, C_long))
