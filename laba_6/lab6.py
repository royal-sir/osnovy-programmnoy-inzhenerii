# Подключаем библиотеки для работы с XML и графиками
import xml.etree.ElementTree as ET
import matplotlib.pyplot as plt

# Настройка шрифта, чтобы русские буквы на графиках не превращались в квадратики
plt.rcParams['font.sans-serif'] = ['Arial', 'DejaVu Sans']


# ЗАДАЧА 1. Загрузка данных и статистика

# Функция читает файл users.xml и возвращает список пользователей
def load_users_data():
    try:
        tree = ET.parse('users.xml')
        users = []
        # Проходим циклом по каждому тегу <user> в файле
        for user_elem in tree.getroot().findall('user'):
            # Создаем словарь с данными одного пользователя
            user = {
                'user_id': int(user_elem.find('user_id').text),
                'name': user_elem.find('name').text,
                'age': int(user_elem.find('age').text),
                'weight': int(user_elem.find('weight').text),
                'fitness_level': user_elem.find('fitness_level').text,
                'workouts': []  # Пустой список, как требовалось в методичке
            }
            users.append(user)
        return users
    except FileNotFoundError:
        print("Файл users.xml не найден")
        return []


# Функция читает файл workouts.xml и возвращает список тренировок
def load_workouts_data():
    try:
        tree = ET.parse('workouts.xml')
        workouts = []
        # Аналогично проходим по каждому тегу <workout>
        for w_elem in tree.getroot().findall('workout'):
            workout = {
                'workout_id': int(w_elem.find('workout_id').text),
                'user_id': int(w_elem.find('user_id').text),
                'date': w_elem.find('date').text,
                'type': w_elem.find('type').text,
                'duration': int(w_elem.find('duration').text),
                'distance': float(w_elem.find('distance').text),
                'calories': int(w_elem.find('calories').text),
                'avg_heart_rate': int(w_elem.find('avg_heart_rate').text),
                'intensity': w_elem.find('intensity').text
            }
            workouts.append(workout)
        return workouts
    except FileNotFoundError:
        print("Файл workouts.xml не найден")
        return []


# Считаем общую статистику по всем тренировкам
def get_stats(users, workouts):
    # Используем sum() с генератором, как советовали в методичке (пункт 3)
    total_calories = sum(w['calories'] for w in workouts)
    total_minutes = sum(w['duration'] for w in workouts)
    total_distance = sum(w['distance'] for w in workouts)

    print("ОБЩАЯ СТАТИСТИКА")
    print("===========================")
    print(f"Всего тренировок: {len(workouts)}")
    print(f"Всего пользователей: {len(users)}")
    print(f"Сожжено калорий: {total_calories}")
    # Переводим минуты в часы и округляем до 1 знака
    print(f"Общее время: {round(total_minutes / 60, 1)} часов")
    print(f"Пройдено дистанции: {round(total_distance, 1)} км\n")


# ==========================================
# ЗАДАЧА 2. Анализ данных
# ==========================================

# Ищем ТОП-3 самых активных пользователей
def analyze_user_activity(users, workouts):
    stats = []
    # Для каждого пользователя считаем его показатели
    for u in users:
        # Фильтруем только тренировки этого пользователя по user_id
        u_workouts = [w for w in workouts if w['user_id'] == u['user_id']]
        
        if len(u_workouts) > 0:
            count = len(u_workouts)
            calories = sum(w['calories'] for w in u_workouts)
            hours = sum(w['duration'] for w in u_workouts) / 60
            
            stats.append({
                'name': u['name'],
                'level': u['fitness_level'],
                'count': count,
                'calories': calories,
                'hours': hours
            })

    # Сортируем список по количеству тренировок (от большего к меньшему)
    stats.sort(key=lambda x: x['count'], reverse=True)

    print("ТОП-3 АКТИВНЫХ ПОЛЬЗОВАТЕЛЕЙ:")
    # Выводим только первые 3 элемента (или меньше, если пользователей мало)
    for i in range(min(3, len(stats))):
        s = stats[i]
        print(f"{i + 1}. {s['name']} ({s['level']}):")
        print(f"   Тренировок: {s['count']}")
        print(f"   Калорий: {s['calories']}")
        print(f"   Время: {round(s['hours'], 1)} часов")
    print()


# Выводим распределение тренировок по типам
def analyze_workout_types(workouts):
    # Сначала собираем все уникальные типы тренировок
    types = []
    for w in workouts:
        if w['type'] not in types:
            types.append(w['type'])

    print("РАСПРЕДЕЛЕНИЕ ПО ТИПАМ ТРЕНИРОВОК:")
    total = len(workouts)

    # Для каждого типа считаем статистику
    for t in types:
        type_workouts = [w for w in workouts if w['type'] == t]
        count = len(type_workouts)
        percent = round(count / total * 100, 1)
        avg_dur = round(sum(w['duration'] for w in type_workouts) / count)
        avg_cal = round(sum(w['calories'] for w in type_workouts) / count)

        print(f"{t.capitalize()}: {count} тренировок ({percent}%)")
        print(f"   Средняя длительность: {avg_dur} мин")
        print(f"   Средние калории: {avg_cal} ккал")
    print()


# Ищем пользователя по имени (используем next(), как в пункте 4 методички)
def find_user_workouts(users, workouts, user_name):
    user = next((u for u in users if u['name'].lower() == user_name.lower()), None)
    
    if user is None:
        return None, []
    
    # Возвращаем самого пользователя и список его тренировок
    user_workouts = [w for w in workouts if w['user_id'] == user['user_id']]
    return user, user_workouts

# Детальный анализ конкретного пользователя
def analyze_user(user, workouts):
    u_workouts = [w for w in workouts if w['user_id'] == user['user_id']]
    
    if len(u_workouts) == 0:
        return

    total_cal = sum(w['calories'] for w in u_workouts)
    total_hours = sum(w['duration'] for w in u_workouts) / 60
    total_dist = sum(w['distance'] for w in u_workouts)
    avg_cal = round(total_cal / len(u_workouts))

    # Считаем, сколько раз встречался каждый тип тренировки
    type_counts = {}
    for w in u_workouts:
        t = w['type']
        if t in type_counts:
            type_counts[t] += 1
        else:
            type_counts[t] = 1
    
    # Находим тип с максимальным количеством (любимый)
    fav_type = max(type_counts, key=type_counts.get)

    print(f"ДЕТАЛЬНЫЙ АНАЛИЗ ДЛЯ ПОЛЬЗОВАТЕЛЯ: {user['name']}")
    print("===========================================")
    print(f"Возраст: {user['age']} лет, Вес: {user['weight']} кг")
    print(f"Уровень: {user['fitness_level']}")
    print(f"Тренировок: {len(u_workouts)}")
    print(f"Сожжено калорий: {total_cal}")
    print(f"Общее время: {round(total_hours, 1)} часов")
    print(f"Пройдено дистанции: {round(total_dist, 1)} км")
    print(f"Средние калории за тренировку: {avg_cal}")
    print(f"Любимый тип тренировки: {fav_type}\n")


# ЗАДАЧА 3. Графики

def plot_all_charts(users, workouts):
    # 1. Круговая диаграмма типов тренировок
    types = []
    counts = []
    for w in workouts:
        if w['type'] in types:
            idx = types.index(w['type'])
            counts[idx] += 1
        else:
            types.append(w['type'])
            counts.append(1)

    plt.figure(figsize=(7, 5))
    plt.pie(counts, labels=types, autopct='%1.1f%%')
    plt.title('Распределение типов тренировок')
    plt.show()

    #2. Столбчатая диаграмма активности (калории)
    names = []
    cals = []
    for u in users:
        u_cals = sum(w['calories'] for w in workouts if w['user_id'] == u['user_id'])
        names.append(u['name'])
        cals.append(u_cals)

    plt.figure(figsize=(8, 5))
    plt.bar(names, cals, color='skyblue')
    plt.title('Активность пользователей (калории)')
    plt.ylabel('Калории')
    plt.xticks(rotation=45)  # Поворачиваем имена, чтобы не накладывались
    plt.tight_layout()
    plt.show()

    # 3. Эффективность тренировок (калории в минуту) 
    eff_values = []
    for t in types:
        t_cal = sum(w['calories'] for w in workouts if w['type'] == t)
        t_dur = sum(w['duration'] for w in workouts if w['type'] == t)
        # Делим калории на время, проверяем деление на ноль
        eff_values.append(t_cal / t_dur if t_dur > 0 else 0)

    plt.figure(figsize=(7, 5))
    plt.bar(types, eff_values, color='lightgreen')
    plt.title('Эффективность тренировок (калории/мин)')
    plt.ylabel('Калории в минуту')
    plt.tight_layout()
    plt.show()

    #4. Сравнительная диаграмма (3 графика в одном окне) 
    dists = []
    times = []
    for u in users:
        u_dists = sum(w['distance'] for w in workouts if w['user_id'] == u['user_id'])
        u_times = sum(w['duration'] for w in workouts if w['user_id'] == u['user_id']) / 60
        dists.append(u_dists)
        times.append(u_times)

    fig, axes = plt.subplots(1, 3, figsize=(14, 5))
    
    axes[0].bar(names, cals, color='coral')
    axes[0].set_title('Калории')
    axes[0].tick_params(axis='x', rotation=45)

    axes[1].bar(names, dists, color='mediumseagreen')
    axes[1].set_title('Дистанция (км)')
    axes[1].tick_params(axis='x', rotation=45)

    axes[2].bar(names, times, color='mediumpurple')
    axes[2].set_title('Время (часы)')
    axes[2].tick_params(axis='x', rotation=45)

    plt.tight_layout()
    plt.show()


# ЗАПУСК ПРОГРАММЫ

# Загружаем данные из файлов
users = load_users_data()
workouts = load_workouts_data()

# Проверяем, что данные загрузились нормально
if len(users) > 0 and len(workouts) > 0:
    # Задача 1
    get_stats(users, workouts)

    # Задача 2
    analyze_user_activity(users, workouts)
    analyze_workout_types(workouts)

    # Анализ для Бориса 
    user, _ = find_user_workouts(users, workouts, "Борис")
    if user:
        analyze_user(user, workouts)

    # Задача 3
    plot_all_charts(users, workouts)
else:
    print("Не удалось загрузить данные. Проверьте XML файлы.")