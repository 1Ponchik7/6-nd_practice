import numpy as np
rows = int(input("Введите количество строк числом: "))  # строки
cols = int(input("Введите количество столбцов числом: ")) # столбцы
matrix = None

def menu():
    print('Главное меню')
    print('1. Задать размер матрицы')
    print('2. Создать массив')
    print('3. Просмотр массива')
    print('4. Функции')
    print('5. Выход')


def set_matric_size():
    pass


def new_matric():
    global matrix
    print('Создание массива')
    print('1. Автоматически')
    print('2. Вручную')
    print('3. Назад')
    user_choice = input("Выберите вариант создания (1-3): ")
    if user_choice == '1':
        matrix = np.random.randint(1, 100, size=(rows, cols))
    elif user_choice == '2':
        matrix = np.zeros((rows, cols))
        for x in range(rows):
            for y in range(cols):
                value = int(input(f'Введите число {x}-ой строки, {y}-ого столбца: '))
                matrix[x, y] = value
    return None


def check_matric():
    pass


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
