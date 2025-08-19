import numpy as np

def calculate(list):
    if len(list) != 9:
        raise ValueError("List must contain nine numbers.") # Return error if the list don't contains 9 elements
    
    matriz = np.array(list).reshape(3, 3) # Transform the list into a matrix 3x3

    mean_columns = matriz.mean(axis=0)
    mean_rows = matriz.mean(axis=1)
    mean_matriz = matriz.mean()

    var_columns = matriz.var(axis=0)
    var_rows = matriz.var(axis=1)
    var_matriz = matriz.var()

    std_columns = matriz.std(axis=0)
    std_rows = matriz.std(axis=1)
    std_matriz = matriz.std()

    max_columns = matriz.max(axis=0)
    max_rows = matriz.max(axis=1)
    max_matriz = matriz.max()

    min_columns = matriz.min(axis=0)
    min_rows = matriz.min(axis=1)
    min_matriz = matriz.min()

    sum_columns = matriz.sum(axis=0)
    sum_rows = matriz.sum(axis=1)
    sum_matriz = matriz.sum()

    calculations = {
        'mean': [mean_columns.tolist(), mean_rows.tolist(), mean_matriz.tolist()],
        'variance': [var_columns.tolist(), var_rows.tolist(), var_matriz.tolist()],
        'standard deviation': [std_columns.tolist(), std_rows.tolist(), std_matriz.tolist()],
        'max': [max_columns.tolist(), max_rows.tolist(), max_matriz.tolist()],
        'min': [min_columns.tolist(), min_rows.tolist(), min_matriz.tolist()],
        'sum': [sum_columns.tolist(), sum_rows.tolist(), sum_matriz.tolist()]
    }

    return calculations