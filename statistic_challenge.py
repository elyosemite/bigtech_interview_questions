import requests
import math

# GET da API do desafio
url = "https://coderbyte.com/api/challenges/json/list-numbers"
r = requests.get(url).json()

nums = r["data"]

# Função para desvio padrão arredondado
def stddev(arr):
    mean = sum(arr) / len(arr)
    var = sum((x - mean) ** 2 for x in arr) / len(arr)
    return round(math.sqrt(var))

# 1. Desvio padrão original
std1 = stddev(nums)

# 2. Remover os dois maiores números
nums_sorted = sorted(nums)
nums_trimmed = nums_sorted[:-2]   # remove os 2 maiores

# 3. Desvio padrão sem os outliers
std2 = stddev(nums_trimmed)

# 4. Output final
print(std1, std2)
