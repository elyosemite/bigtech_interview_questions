"""
Matrix traversal with a specific format
"""
def hourglassSum(matrix, i, j):
    total = (
        matrix[i][j] + matrix[i][j+1] + matrix[i][j+2] +
            matrix[i+1][j+1] +
            matrix[i+2][j] + matrix[i+2][j+1] + matrix[i+2][j+2]
    )
    return total

# That function is used here
def find_max_hourglass(matrix):
    rows = len(matrix)
    cols = len(matrix[0])
    max_sum = float('-Inf')

    for i in range(rows-2):
        for j in range(cols-2):
            current_sum = hourglassSum(matrix, i, j)
            if current_sum > max_sum:
                max_sum = current_sum
    return max_sum

print(find_max_hourglass([
    [-9, -9, -9,  1, 1, 1 ],
    [0, -9,  0,  4, 3, 2],
    [-9, -9, -9,  1, 2, 3],
    [0,  0,  8,  6, 6, 0],
    [0,  0,  0, -2, 0, 0],
    [0,  0,  1,  2, 4, 0]]))