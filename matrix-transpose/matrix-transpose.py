import numpy as np

def matrix_transpose(A):
    """
    Return the transpose of matrix A (swap rows and columns).
    """
    
    num_mat=np.array(A)
    transpose=np.transpose(num_mat)
    return transpose
