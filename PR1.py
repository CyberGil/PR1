# Простой калькулятор для путешественников
# Практическая работа для GitHub

def km_to_miles():
    """Конвертирует километры в мили"""
    print("\n--- Конвертер километров в мили ---")
    try:
        km = float(input("Введите расстояние в километрах: "))
        miles = km * 0.621371
        print(f"{km} км = {miles:.2f} миль")
    except ValueError:
        print("Ошибка! Пожалуйста, введите число.")

def trip_cost():
    """Рассчитывает стоимость поездки"""
    print("\n--- Расчет стоимости поездки ---")
    try:
        distance = float(input("Введите расстояние (км): "))
        fuel_consumption = float(input("Введите расход топлива (л/100 км): "))
        fuel_price = float(input("Введите цену топлива (руб/л): "))
        
        total_fuel = (distance / 100) * fuel_consumption
        total_cost = total_fuel * fuel_price
        
        print(f"\nРезультаты расчета:")
        print(f"Расстояние: {distance} км")
        print(f"Потребуется топлива: {total_fuel:.1f} л")
        print(f"Общая стоимость: {total_cost:.2f} руб.")
    except ValueError:
        print("Ошибка! Пожалуйста, вводите только числа.")

def main():
    """Главная функция программы"""
    print("🚗 Добро пожаловать в калькулятор путешественника! 🚗")
    
    while True:
        print("\nВыберите действие:")
        print("1 - Конвертировать километры в мили")
        print("2 - Рассчитать стоимость поездки")
        print("3 - Выйти из программы")
        
        choice = input("Ваш выбор (1/2/3): ")
        
        if choice == '1':
            km_to_miles()
        elif choice == '2':
            trip_cost()
        elif choice == '3':
            print("Спасибо за использование программы! Хорошей поездки! 🛣️")
            break
        else:
            print("Неверный выбор. Пожалуйста, выберите 1, 2 или 3.")

# Запуск программы
if __name__ == "__main__":
    main()
