"""
Тестування програми складання розкладу
"""
from schedule import Teacher, create_schedule


def test_successful_schedule():
    """Тест успішного створення розкладу"""
    print("Тест 1: Успішне створення розкладу")
    print("-" * 60)
    
    subjects = {'Математика', 'Фізика', 'Хімія', 'Інформатика', 'Біологія'}
    
    teachers = [
        Teacher('Олександр', 'Іваненко', 45, 'o.ivanenko@example.com', 
                {'Математика', 'Фізика'}),
        Teacher('Марія', 'Петренко', 38, 'm.petrenko@example.com', 
                {'Хімія'}),
        Teacher('Сергій', 'Коваленко', 50, 's.kovalenko@example.com', 
                {'Інформатика', 'Математика'}),
        Teacher('Наталія', 'Шевченко', 29, 'n.shevchenko@example.com', 
                {'Біологія', 'Хімія'}),
        Teacher('Дмитро', 'Бондаренко', 35, 'd.bondarenko@example.com', 
                {'Фізика', 'Інформатика'}),
        Teacher('Олена', 'Гриценко', 42, 'o.grytsenko@example.com', 
                {'Біологія'}),
    ]

    schedule = create_schedule(subjects, teachers)
    
    if schedule:
        print("✓ Розклад створено успішно")
        print(f"Кількість викладачів: {len(schedule)}")
        
        # Перевірка покриття
        covered = set()
        for teacher in schedule:
            covered |= teacher.assigned_subjects
        
        print(f"Покриті предмети: {covered}")
        print(f"Всі предмети покриті: {covered == subjects}")
    else:
        print("✗ Помилка: розклад не створено")
    
    print()


def test_impossible_schedule():
    """Тест неможливості створення розкладу"""
    print("Тест 2: Неможливість покрити всі предмети")
    print("-" * 60)
    
    subjects = {'Математика', 'Фізика', 'Хімія', 'Інформатика', 'Біологія', 'Астрономія'}
    
    teachers = [
        Teacher('Олександр', 'Іваненко', 45, 'o.ivanenko@example.com', 
                {'Математика', 'Фізика'}),
        Teacher('Марія', 'Петренко', 38, 'm.petrenko@example.com', 
                {'Хімія'}),
    ]

    schedule = create_schedule(subjects, teachers)
    
    if schedule is None:
        print("✓ Коректно визначено, що неможливо покрити всі предмети")
    else:
        print("✗ Помилка: очікувалось None")
    
    print()


def test_age_priority():
    """Тест пріоритету віку при однаковому покритті"""
    print("Тест 3: Вибір наймолодшого викладача при однаковому покритті")
    print("-" * 60)
    
    subjects = {'Математика'}
    
    teachers = [
        Teacher('Старший', 'Викладач', 50, 'old@example.com', {'Математика'}),
        Teacher('Молодший', 'Викладач', 30, 'young@example.com', {'Математика'}),
    ]

    schedule = create_schedule(subjects, teachers)
    
    if schedule and len(schedule) == 1:
        selected = schedule[0]
        if selected.age == 30:
            print(f"✓ Обрано наймолодшого викладача: {selected.first_name} {selected.last_name}, {selected.age} років")
        else:
            print(f"✗ Помилка: обрано не наймолодшого викладача")
    else:
        print("✗ Помилка: неправильна кількість викладачів")
    
    print()


def test_greedy_selection():
    """Тест жадібного вибору (максимальне покриття)"""
    print("Тест 4: Жадібний алгоритм обирає викладача з максимальним покриттям")
    print("-" * 60)
    
    subjects = {'Математика', 'Фізика', 'Хімія'}
    
    teachers = [
        Teacher('Один', 'Предмет', 30, 'one@example.com', {'Математика'}),
        Teacher('Три', 'Предмети', 40, 'three@example.com', {'Математика', 'Фізика', 'Хімія'}),
    ]

    schedule = create_schedule(subjects, teachers)
    
    if schedule and len(schedule) == 1:
        selected = schedule[0]
        if len(selected.assigned_subjects) == 3:
            print(f"✓ Обрано викладача з максимальним покриттям: {selected.first_name} {selected.last_name}")
            print(f"  Покриває {len(selected.assigned_subjects)} предмети: {selected.assigned_subjects}")
        else:
            print(f"✗ Помилка: неправильний вибір")
    else:
        print("✗ Помилка: неправильна кількість викладачів")
    
    print()


if __name__ == '__main__':
    print("\n" + "=" * 60)
    print("ТЕСТУВАННЯ ПРОГРАМИ СКЛАДАННЯ РОЗКЛАДУ")
    print("=" * 60 + "\n")
    
    test_successful_schedule()
    test_impossible_schedule()
    test_age_priority()
    test_greedy_selection()
    
    print("=" * 60)
    print("Тестування завершено")
    print("=" * 60)
