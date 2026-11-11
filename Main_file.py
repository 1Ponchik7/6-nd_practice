import numpy as np


class MatrixApp:
    def __init__(self):
        self.rows = None
        self.cols = None
        self.matrix = None

    def menu(self):
        print('Главное меню')
        print('1. Задать размер матрицы')
        print('2. Создать массив')
        print('3. Просмотр массива')
        print('4. Функции')
        print('5. Выход')

    def set_matric_size(self):
        self.rows = int(input("Введите количество строк числом: "))
        self.cols = int(input("Введите количество столбцов числом: "))
        print('Размер задан!')
        print('-----------------------')

    def new_matric(self):
        if self.rows is None or self.cols is None:
            print('Сперва задайте размер массива!')
            print('-----------------------')
            return

        print('Создание массива')
        print('1. Автоматически')
        print('2. Вручную')
        print('3. Назад')
        user_choice = input("Выберите вариант создания (1-3): ")

        if user_choice == '1':
            self.matrix = np.random.randint(0, 100, size=(self.rows, self.cols))
            print('Массив создан')
            print('-----------------------')
        elif user_choice == '2':
            self.matrix = np.zeros((self.rows, self.cols), dtype=int)
            for x in range(self.rows):
                for y in range(self.cols):
                    value = int(
                        input(
                            f'Введите число {x + 1}-ой строки, {y + 1}-ого столбца: '
                        )
                    )
                    self.matrix[x, y] = value
            print('Массив создан')
            print('-----------------------')

    def check_matric(self):
        if self.matrix is None:
            print('Матрица не создана!')
            print('-----------------------')
        else:
            print(self.matrix)
            print('-----------------------')

    def func_n1(self):
        if self.matrix is None:
            print('Матрица не создана!')
            print('-----------------------')
        else:
            diagonal = sum(np.diag(self.matrix))
            print(f'Сумма главной диагонали: {diagonal}')
            print('-----------------------')

    def func_n2(self):
        if self.matrix is None:
            print('Матрица не создана!')
            print('-----------------------')
        else:
            self.matrix[:, [0, -1]] = self.matrix[:, [-1, 0]].copy()
            print('Матрица изменена')
            print('-----------------------')

    def func_n3(self):
        if self.matrix is None:
            print('Матрица не создана!')
            print('-----------------------')
        else:
            first = sum(self.matrix[0])
            for x in range(len(self.matrix)):
                for y in range(len(self.matrix[0])):
                    if self.matrix[x, y] < first:
                        self.matrix[x, y] = first
            print('Матрица изменена')
            print('-----------------------')

    def func_n4(self):
        if self.matrix is None:
            print('Матрица не создана!')
            print('-----------------------')
        else:
            for i in range(len(self.matrix)):
                if 0 in self.matrix[i]:
                    print(f'В строке номер {i + 1} есть ноль')
                    continue
                else:
                    print(f'Сумма чисел в строке {i + 1} равно: {sum(self.matrix[i])}')
            print('-----------------------')

    def func_n5(self):
        if self.matrix is None:
            print('Матрица не создана!')
            print('-----------------------')
        else:
            sum_rows = self.matrix.sum(axis=1)
            sum_cols = self.matrix.sum(axis=0)
            print(f'Сумма(ы) строк: {sum_rows}, сумма(ы) столбцов: {sum_cols}')
            print('-----------------------')

    def choice_func(self):
        print('Выбор функции')
        print('1. Сумма главной диагонали')
        print('2. Перенос первого и последнего столбца')
        print('3. Замена элементов на сумму первой строки')
        print('4. Нахождение суммы строк без нуля')
        print('5. Вычисление суммы строк и столбцов')
        print('6. Назад')
        while True:
            choice = input("Выберите функцию (1-6): ")
            print('-----------------------')
            if choice == '1':
                self.func_n1()
            elif choice == '2':
                self.func_n2()
            elif choice == '3':
                self.func_n3()
            elif choice == '4':
                self.func_n4()
            elif choice == '5':
                self.func_n5()
            elif choice == '6':
                break

    def run(self):
        while True:
            self.menu()
            choice = input("Выберите пункт (1-5): ")
            print('-----------------------')
            if choice == '1':
                self.set_matric_size()
            elif choice == '2':
                self.new_matric()
            elif choice == '3':
                self.check_matric()
            elif choice == '4':
                self.choice_func()
            elif choice == '5':
                break


if __name__ == '__main__':
    app = MatrixApp()
    app.run()