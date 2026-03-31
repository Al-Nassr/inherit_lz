from animal import Dog

def main():
    print('--- Создание объекта собаки ---')
    name = input('Введите имя собаки: ')
    age = int(input('Введите возраст собаки: '))
    species = input('Введите вид собаки: ')
    breed = input('Введите породу: ')
    guard_status = input('Введите статус охраны (да/нет): ')

    dog = Dog(name, age, species, breed, guard_status)

    print()
    dog.info()
    dog.make_sound()
    dog.guard_house()

if __name__ == '__main__':
    main()
