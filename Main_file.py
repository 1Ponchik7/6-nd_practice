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
    rows = int(input("Введите количество строк числом: "))
    cols = int(input("Введите количество столбцов числом: "))
    print('Размер задан!')
    print('-----------------------')


def new_matric():
    if rows is None or cols is None:
        print('Сперва задайте размер массива!')
        print('-----------------------')
        return None
    global matrix
    print('Создание массива')
    print('1. Автоматически')
    print('2. Вручную')
    print('3. Назад')
    user_choice = input("Выберите вариант создания (1-3): ")
    if user_choice == '1':
        matrix = np.random.randint(1, 100, size=(rows, cols))
        print('Массив создан')
        print('-----------------------')
    elif user_choice == '2':
        matrix = np.zeros((rows, cols), dtype=int)
        for x in range(rows):
            for y in range(cols):
                value = int(
                    input(
                        f'Введите число {x + 1}-ой строки, {y + 1}-ого столбца: '
                    )
                )
                matrix[x, y] = value
        print('Массив создан')
        print('-----------------------')
    return None


def check_matric():
    if matrix is None:
        print('Матрица не создана!')
        print('-----------------------')
    else:
        print(matrix)
        print('-----------------------')


def func_n1(matrix):
    if matrix is None:
        print('Матрица не создана!')
        print('-----------------------')
    else:
        diagonal = sum(np.diag(matrix))
        print(f'Сумма главной диагонали: {diagonal}')
        print('-----------------------')


def func_n2():
    global matrix
    if matrix is None:
        print('Матрица не создана!')
        print('-----------------------')
    else:
        matrix[:, [0, -1]] = matrix[:, [-1, 0]].copy()
        print('Матрица изменена')
        print('-----------------------')


def func_n3():
    global matrix
    if matrix is None:
        print('Матрица не создана!')
        print('-----------------------')
    else:
        first = sum(matrix[0])
        for x in range(len(matrix)):
            for y in range(len(matrix[0])):
                if matrix[x, y] < first:
                    matrix[x, y] = first
        print('Матрица изменена')
        print('-----------------------')


def func_n4():
    if matrix is None:
        print('Матрица не создана!')
        print('-----------------------')
    else:
        for rows in range(len(matrix)):
            if 0 in matrix[rows]:
                print(f'В строке номер {rows + 1} есть ноль')
                continue
            else:
                print(f'Сумма чисел в строке {rows + 1} равно: {sum(matrix[rows])}')
        print('-----------------------')


def func_n5(matrix):
    if matrix is None:
        print('Матрица не создана!')
        print('-----------------------')
    else:
        sum_rows = matrix.sum(axis=1)
        sum_cols = matrix.sum(axis=0)
    print(f'Сумма(ы) строк: {sum_rows}, сумма(ы) столбцов: {sum_cols}')
    print('-----------------------')


def choice_func():
    print('Выбор функции')
    print('1. Сумма главной диагонали')
    print('2. Перенос первого и последнего столбца')
    print('3. Замена элементов на сумму первой строки')
    print('4. Нахождение суммы строк без нуля')
    print('5. Вычисление суммы срок и столбцов')
    print('6. Назад')
    while True:
        choice = input("Выберите функцию (1-6): ")
        print('-----------------------')
        if choice == '1':
            func_n1(matrix)
        elif choice == '2':
            func_n2()
        elif choice == '3':
            func_n3()
        elif choice == '4':
            func_n4()
        elif choice == '5':
            func_n5(matrix)
        elif choice == '6':
            break


while True:
    menu()
    choice = input("Выберите пункт (1-5): ")
    print('-----------------------')
    if choice == '1':
        set_matric_size()
    elif choice == '2':
        new_matric()
    elif choice == '3':
        check_matric()
    elif choice == '4':
        choice_func()
    elif choice == '5':
        break
