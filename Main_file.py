import numpy as np
rows = None
cols = None
matrix = None

def menu():
    print('Главное меню')
    print('1. Задать размер матрицы')
    print('2. Создать массив')
    print('3. Просмотр массива')
    print('4. Функции')
    print('5. Выход')


def set_matric_size():
    global rows, cols
    rows = int(input("Введите количество строк числом: "))  # строки
    cols = int(input("Введите количество столбцов числом: ")) # столбцы
    print('Размер задан!')


def new_matric():
    if rows == None or cols == None:
        print('Сперва задайте размер массива!\n')
        return None
    global matrix
    print('Создание массива')
    print('1. Автоматически')
    print('2. Вручную')
    print('3. Назад')
    user_choice = input("Выберите вариант создания (1-3): ")
    if user_choice == '1':
        matrix = np.random.randint(1, 100, size=(rows, cols))
        print('Массив создан\n')
    elif user_choice == '2':
        matrix = np.zeros((rows, cols))
        for x in range(rows):
            for y in range(cols):
                value = int(input(f'Введите число {x + 1}-ой строки, {y + 1}-ого столбца: '))
                matrix[x, y] = value
        print('Массив создан\n')
    return None


def check_matric():
    if matrix is None:
        print('Матрица не создана!')
    else:
        print(matrix)


while True:
    menu()
    choice = input("Выберите пункт (1-5): ")
    if choice == '1':
        set_matric_size()
    elif choice == '2':
        new_matric()
    elif choice == '3':
        check_matric()
    elif choice == '4':
        ...
    elif choice == '5':
        break
