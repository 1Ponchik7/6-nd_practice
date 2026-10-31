rows = int(input("Введите количество строк числом: "))  # строки
cols = int(input("Введите количество столбцов числом: "))  # столбцы

# Создаем матрицу 3x4, заполненную нулями
matrix = [[0 for j in range(cols)] for i in range(rows)]
print(matrix)