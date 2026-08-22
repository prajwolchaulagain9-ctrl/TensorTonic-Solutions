import numpy as np

def sigmoid(x: list | float) -> np.ndarray | float:
    """
    Vectorized sigmoid function.
    """
    # Write code here
    np_array = np.array(x)
    result = 1 / (1 + np.exp(-np_array))
    
    # If the original input was a scalar, extract and return it as a pure float
    if isinstance(x, (int, float)):
        return float(result)
        
    return result