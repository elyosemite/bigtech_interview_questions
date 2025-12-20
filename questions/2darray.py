def traversal_linear(matrix):
    rows = len(matrix)
    cols = len(matrix[0])

    for i in range(rows): # for each row
        for j in range(cols): # for each column
            print(matrix[i][j])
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

traversal_linear([[1,2,3], [4,5,6], [7,8,9]])
