rows = int(input("Введите количество строк числом: "))  # строки
cols = int(input("Введите количество столбцов числом: "))  # столбцы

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
    pass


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
