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
# 두 벡터의 내적을 길이로 나눠서 방향이 얼마나 비슷한지 구하는 함수
# ==================================================
def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


if __name__ == "__main__":
    print (cosine_similarity(A, B))
    print (cosine_similarity(A, C))
    print (cosine_similarity(B, C))
    print (cosine_similarity(B, C_long))