# Визначення класу Teacher
class Teacher:
    def __init__(self, first_name, last_name, age, email, can_teach_subjects):
        """
        Ініціалізація викладача
        
        Args:
            first_name (str): Ім'я викладача
            last_name (str): Прізвище викладача
            age (int): Вік викладача
            email (str): Електронна пошта викладача
            can_teach_subjects (set): Множина предметів, які може викладати
        """
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.email = email
        self.can_teach_subjects = can_teach_subjects
        self.assigned_subjects = set()  # Предмети, які призначені викладачу
    
    def __repr__(self):
        return f"Teacher({self.first_name} {self.last_name}, {self.age} років)"


def create_schedule(subjects, teachers):
    """
    Створює розклад занять використовуючи жадібний алгоритм
    
    Args:
        subjects (set): Множина предметів, які потрібно покрити
        teachers (list): Список викладачів
    
    Returns:
        list: Список викладачів з призначеними предметами або None, якщо неможливо покрити всі предмети
    """
    # Створюємо копію множини предметів для відстеження непокритих предметів
    uncovered_subjects = subjects.copy()
    
    # Список викладачів, які будуть призначені
    selected_teachers = []
    
    # Створюємо копію списку викладачів для роботи
    available_teachers = [teacher for teacher in teachers]
    
    # Поки є непокриті предмети
    while uncovered_subjects:
        # Знаходимо найкращого кандидата
        best_teacher = None
        max_coverage = 0
        
        for teacher in available_teachers:
            # Знаходимо предмети, які може викладати цей викладач і які ще не покриті
            coverage = teacher.can_teach_subjects & uncovered_subjects
            coverage_count = len(coverage)
            
            # Якщо цей викладач може покрити більше предметів
            if coverage_count > max_coverage:
                best_teacher = teacher
                max_coverage = coverage_count
            # Якщо кількість предметів однакова, обираємо наймолодшого
            elif coverage_count == max_coverage and coverage_count > 0:
                if best_teacher is None or teacher.age < best_teacher.age:
                    best_teacher = teacher
        
        # Якщо не знайдено викладача, який може покрити хоча б один предмет
        if best_teacher is None or max_coverage == 0:
            return None
        
        # Призначаємо предмети викладачу
        subjects_to_assign = best_teacher.can_teach_subjects & uncovered_subjects
        best_teacher.assigned_subjects = subjects_to_assign
        
        # Видаляємо покриті предмети
        uncovered_subjects -= subjects_to_assign
        
        # Додаємо викладача до списку обраних
        selected_teachers.append(best_teacher)
        
        # Видаляємо викладача зі списку доступних
        available_teachers.remove(best_teacher)
    
    return selected_teachers


if __name__ == '__main__':
    # Множина предметів
    subjects = {'Математика', 'Фізика', 'Хімія', 'Інформатика', 'Біологія'}
    
    # Створення списку викладачів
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

    # Виклик функції створення розкладу
    schedule = create_schedule(subjects, teachers)

    # Виведення розкладу
    if schedule:
        print("Розклад занять:")
        print("=" * 60)
        for teacher in schedule:
            print(f"{teacher.first_name} {teacher.last_name}, {teacher.age} років, email: {teacher.email}")
            print(f"   Викладає предмети: {', '.join(sorted(teacher.assigned_subjects))}\n")
        
        print("=" * 60)
        print(f"Загальна кількість викладачів у розкладі: {len(schedule)}")
        
        # Перевірка, що всі предмети покриті
        covered = set()
        for teacher in schedule:
            covered |= teacher.assigned_subjects
        print(f"Покриті предмети: {', '.join(sorted(covered))}")
    else:
        print("Неможливо покрити всі предмети наявними викладачами.")
