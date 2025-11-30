import numpy as np


def calculate(list_numbers):

    # Validate input length
    if len(list_numbers) != 9:
        raise ValueError("List must contain nine numbers.")

    # Convert list → 3×3 numpy array
    matrix = np.array(list_numbers).reshape(3, 3)

    # Build the result dictionary
    calculations = {
        'mean': [
            np.mean(matrix, axis=0).tolist(),
            np.mean(matrix, axis=1).tolist(),
            float(np.mean(matrix))
        ],
        'variance': [
            np.var(matrix, axis=0).tolist(),
            np.var(matrix, axis=1).tolist(),
            float(np.var(matrix))
        ],
        'standard deviation': [
            np.std(matrix, axis=0).tolist(),
            np.std(matrix, axis=1).tolist(),
            float(np.std(matrix))
        ],
        'max': [
            np.max(matrix, axis=0).tolist(),
            np.max(matrix, axis=1).tolist(),
            int(np.max(matrix))
        ],
        'min': [
            np.min(matrix, axis=0).tolist(),
            np.min(matrix, axis=1).tolist(),
            int(np.min(matrix))
        ],
        'sum': [
            np.sum(matrix, axis=0).tolist(),
            np.sum(matrix, axis=1).tolist(),
            int(np.sum(matrix))
        ]
    }

    return calculations
