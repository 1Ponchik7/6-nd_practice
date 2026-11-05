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


def new_matric():
    if rows is None or cols is None:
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
        matrix = np.zeros((rows, cols), dtype=int)
        for x in range(rows):
            for y in range(cols):
                value = int(
                    input(
                        f'Введите число {x + 1}-ой строки, {y + 1}-ого столбца: '
                    )
                )
                matrix[x, y] = value
        print('Массив создан\n')
    return None


def check_matric():
    if matrix is None:
        print('Матрица не создана!')
    else:
        print(matrix)


def func_n1():
    pass


def func_n2():
    pass


def func_n3():
    pass


def func_n4():
    pass


def func_n5():
    pass


def choice_func():
    print('Выбор функции')
    print('1. Сумма главной диагонали')
    print('2. Перенос первого и последнего столбца')
    print('3. Замена элементов на сумму первой строки')
    print('4. Нахождение суммы в строках без нуля')
    print('5. Вычисление суммы срок и столбцов')
    print('6. Назад')
    while True:
        menu()
        choice = input("Выберите функцию (1-4): ")
        if choice == '1':
            func_n1()
        elif choice == '2':
            func_n2()
        elif choice == '3':
            func_n3()
        elif choice == '4':
            func_n4()
        elif choice == '5':
            func_n5()
        elif choice == '6':
            break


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
        choice_func()
    elif choice == '5':
        break
