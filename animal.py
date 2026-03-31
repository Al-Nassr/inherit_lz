# Задание №1


class Animal:
    def __init__ (self, name, age, species):      # атрибуты  
        self.name = name
        self.age = age
        self.species = species


    def make_sound(self):                       # методы
        print('Издаёт звук')

    def info(self):
        print('Имя: ', self.name)
        print('Возраст: ', self.age)
        print('Вид животного: ', self.species)


    def __del__(self):                          # деструктор
        print('----Объект удалён----')



# дочерний класс
class Dog(Animal):
    def __init__ (self, name, age, species, breed, guard_status):
        super().__init__(name, age, species)        # вызываем конструктор родительского класса 
        self.breed = breed
        self.guard_status = guard_status

    def info(self):
         print( '----','Информация о собаке','----')
         super().info()
         print('Порода: ', self.breed)
         print('Статус охраны: ', self.guard_status)

    def guard_house(self):
            print('-Чем занята собака?')
            if self.guard_status == 'да':
                print('-Охраняет дом')
            elif self.guard_status == 'нет':
                print('-Отдыхает') 
            else:
                print('Введен неверный статус охраны')