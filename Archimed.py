p_water = 1000#плотность воды кг/м3
g = 9.8#ускорение свободного падения м/с2
def check(mass, volume, d):#функция для проверки плавучести
    f_archimed = p_water * g * volume#считаем силу Архимеда и силу тяжести
    f_gravity = mass * g
    print("Сила Архимеда:", round(f_archimed, 2), "Н")
    print("Сила тяжести:", round(f_gravity, 2), "Н")
    if f_archimed > f_gravity:#проверяем условие плавучести
        return "объект ПЛАВУЧИЙ (выталкивается на поверхность)."
    elif f_archimed == f_gravity or d <= p_water:
        return "объект ПЛАВУЧИЙ (держится в воде)."
    else:
        return "объект НЕ ПЛАВУЧИЙ (утонет)."
def start_archimed():
    mass = float(input("Введите массу тела (в кг): "))#просим пользователя ввести все 3 параметра из условия
    volume = float(input("Введите объем погруженной части (в м3): "))
    d = float(input("Введите плотность объекта (в кг/м3): "))
    is_f = check(mass, volume, d)#вызываем функцию и получаем готовую фразу
    print("Результат:", is_f)#сразу выводим её на экран  
if __name__ == "__main__":
    start_archimed()