import os

from diary import Diary
from exercise import Exercise
from workout import Workout
from workout_builder import WorkoutBuilder
from exercise_catalog import ExerciseCatalog


def run_test():
    running = Exercise(name="Ранкова пробіжка", activity_type="Кардіо", met=9.8)

    print("=== ТЕСТ ОДНІЄЇ ВПРАВИ ===")
    print(f"Назва: {running.get_name()}")
    print(f"Тип: {running.get_activity_type()}")
    print(f"MET: {running.get_met()}")

    result = running.calculate_calories(weight_kg=70, duration_min=45)
    print(f"Калорії за 45 хв бігу (70 кг): {result['calories']} ккал")

    print("\n=== ТЕСТ ОБРОБКИ ПОМИЛОК ===")
    try:
        Exercise(name="Невірна вправа", activity_type="Тест", met=-5)
    except ValueError as e:
        print(f"Очікувана помилка (негативний MET): {e}")

    try:
        running.calculate_calories(weight_kg=-10, duration_min=30)
    except ValueError as e:
        print(f"Очікувана помилка (негативна вага): {e}")

    try:
        running.calculate_calories(weight_kg=70, duration_min=0)
    except ValueError as e:
        print(f"Очікувана помилка (нульова тривалість): {e}")

    print("\n=== ТЕСТ КАТАЛОГУ ВПРАВ ===")
    if os.path.exists("test_met_values.json"):
        os.remove("test_met_values.json")
    catalog = ExerciseCatalog("test_met_values.json")

    print(f"Базові вправи у каталозі: {catalog.list_exercises()}")

    result2 = catalog.calculate_calories_for("Біг", weight_kg=65, duration_min=40)
    print(f"Калорії для 'Біг' (40 хв, 65 кг): {result2['calories']} ккал")

    print("\n=== ДОДАВАННЯ НОВОЇ ВПРАВИ ===")
    catalog.add_exercise("Бокс", "Кардіо", met=10.3)
    print(f"Каталог після додавання: {catalog.list_exercises()}")

    result3 = catalog.calculate_calories_for("Бокс", weight_kg=65, duration_min=30)
    print(f"Калорії для 'Бокс' (30 хв, 65 кг): {result3['calories']} ккал")

    print("\n=== ТЕСТ ПОВТОРНОГО ДОДАВАННЯ ===")
    try:
        catalog.add_exercise("Бокс", "Кардіо", met=12.0)
    except ValueError as e:
        print(f"Очікувана помилка (вправа вже існує): {e}")

    print("\n=== ТЕСТ ПОШУКУ НЕІСНУЮЧОЇ ВПРАВИ ===")
    try:
        catalog.get_exercise("Танці")
    except ValueError as e:
        print(f"Очікувана помилка (вправи немає): {e}")

    print("\n=== ТЕСТ ПОЛІМОРФІЗМУ: ВИДИ ВПРАВ ===")
    for name in ["Біг", "Йога", "Силове тренування", "Бокс"]:
        exercise = catalog.get_exercise(name)
        calories = exercise.calculate_calories(weight_kg=70, duration_min=30)["calories"]
        print(f"{type(exercise).__name__}: {name}, 30 хв, 70 кг -> {calories} ккал")
        print(f"  Порада: {exercise.get_advice()}")

    plain_strength = Exercise("Звичайна вправа", "сила", 6.0)
    base_calories = plain_strength.calculate_calories(70, 30)["calories"]
    strength_calories = catalog.get_exercise("Силове тренування").calculate_calories(70, 30)["calories"]
    print(f"Та сама формула без підкласу: {base_calories} ккал, силова вправа: {strength_calories} ккал")

    print("\n=== ТЕСТ ПЕРЕВИЗНАЧЕНИХ МЕТОДІВ ПІДКЛАСІВ ===")
    plain = Exercise("Звичайна вправа", "інше", 4.0)
    for exercise in [catalog.get_exercise("Біг"), catalog.get_exercise("Йога"),
                     catalog.get_exercise("Силове тренування"), plain]:
        print(f"{type(exercise).__name__}: інтенсивність - {exercise.get_intensity_level()}, "
              f"рекомендовано - {exercise.get_recommended_duration_min()} хв")

    print("\n=== ТЕСТ ВЛАСНИХ МЕТОДІВ ПІДКЛАСІВ ===")
    running = catalog.get_exercise("Біг")
    print(f"Цільовий пульс для 20 років: {running.get_target_heart_rate(20)}")
    print(f"Відстань за 30 хв при 10 км/год: {running.calculate_distance_km(10, 30)} км")

    strength = catalog.get_exercise("Силове тренування")
    print(f"Піднятий вантаж (3 підходи по 10 разів, 40 кг): {strength.calculate_volume(3, 10, 40)} кг")
    print(f"Час відпочинку між підходами: {strength.get_rest_time_sec()} с")

    yoga = catalog.get_exercise("Йога")
    print(f"Час утримання пози: {yoga.get_hold_time_sec()} с")

    try:
        running.get_target_heart_rate(0)
    except ValueError as e:
        print(f"Очікувана помилка (вік 0): {e}")

    try:
        strength.calculate_volume(0, 10, 40)
    except ValueError as e:
        print(f"Очікувана помилка (0 підходів): {e}")

    print("\n=== ТЕСТ ПОШУКУ І СОРТУВАННЯ ===")
    print(f"Пошук 'біг': {[ex.get_name() for ex in catalog.search_by_name('біг')]}")
    sorted_list = catalog.list_sorted_by_met(reverse=True)
    print(f"За спаданням MET: {[ex.get_name() for ex in sorted_list]}")

    print("\n=== ТЕСТ ЗБЕРЕЖЕННЯ І ВІДНОВЛЕННЯ ===")
    restored = ExerciseCatalog("test_met_values.json")
    print(f"Відновлено з файлу: {restored.list_exercises()}")
    print(f"'Бокс' після відновлення: {type(restored.get_exercise('Бокс')).__name__}")
    print(f"'Силове тренування' після відновлення: "
          f"{type(restored.get_exercise('Силове тренування')).__name__}")

    print("\n=== ТЕСТ КОМПОЗИЦІЇ (Workout -> WorkoutPart) ===")
    workout = Workout("Ранкове тренування", weight_kg=70)

    warmup = workout.add_part("Розминка")
    warmup.add_exercise(catalog.get_exercise("Ходьба"), duration_min=10)
    warmup.add_exercise(catalog.get_exercise("Йога"), duration_min=5)

    main_part = workout.add_part("Основна частина")
    main_part.add_exercise(catalog.get_exercise("Біг"), duration_min=30)
    main_part.add_exercise(catalog.get_exercise("Силове тренування"), duration_min=15)

    print(workout)
    print(f"Загальна тривалість: {workout.get_total_duration()} хв")
    print(f"Загальні калорії: {workout.get_total_calories()} ккал")
    for info in workout.get_parts_info():
        print(f"  {info['part']}: {info['exercises']}, {info['duration_min']} хв, {info['calories']} ккал")

    try:
        warmup.add_exercise(catalog.get_exercise("Біг"), duration_min=0)
    except ValueError as e:
        print(f"Очікувана помилка (нульова тривалість вправи): {e}")

    try:
        Workout("Погане тренування", weight_kg=0)
    except ValueError as e:
        print(f"Очікувана помилка (нульова вага): {e}")

    print("\n=== ТЕСТ ПАТЕРНУ BUILDER (WorkoutBuilder) ===")
    builder = WorkoutBuilder(catalog, "Вечірнє тренування", weight_kg=65)
    evening = (
        builder.add_part("Розминка")
        .add_exercise("Ходьба", 10)
        .add_exercise("Йога", 5)
        .add_part("Основна частина")
        .add_exercise("Велосипед", 25)
        .build()
    )
    print(evening)
    print(f"Загальна тривалість: {evening.get_total_duration()} хв")
    print(f"Загальні калорії: {evening.get_total_calories()} ккал")
    for info in evening.get_parts_info():
        print(f"  {info['part']}: {info['exercises']}, {info['duration_min']} хв, {info['calories']} ккал")

    second = builder.add_part("Заминка").add_exercise("Йога", 10).build()
    print(f"Другий результат того самого будівельника: {second}")
    print(f"Це інший об'єкт: {second is not evening}, у першого частин: {evening.get_parts_count()}")

    try:
        WorkoutBuilder(catalog, "Тест", 70).add_exercise("Біг", 10)
    except ValueError as e:
        print(f"Очікувана помилка (вправа без частини): {e}")

    try:
        WorkoutBuilder(catalog, "Тест", 70).build()
    except ValueError as e:
        print(f"Очікувана помилка (тренування без частин): {e}")

    try:
        WorkoutBuilder(catalog, "Тест", 70).add_part("Порожня").build()
    except ValueError as e:
        print(f"Очікувана помилка (порожня частина): {e}")

    try:
        WorkoutBuilder(catalog, "Тест", 70).add_part("Частина").add_exercise("Танці", 10)
    except ValueError as e:
        print(f"Очікувана помилка (вправи немає у каталозі): {e}")

    print("\n=== ТЕСТ ЗАПИСУ ТРЕНУВАНЬ У ЩОДЕННИК ===")
    diary = Diary()
    entry = diary.get_or_create_entry("2026-11-20")
    entry.add_workout(workout)
    entry.add_workout(evening)
    print(f"Тренувань за день: {len(entry.get_workouts())}")
    print(f"Спалено за день: {entry.get_burned_calories()} ккал")
    print(f"Досягнення: {entry.check_achievements()}")

    print("\n=== ТЕСТ АГРЕГАЦІЇ (вправа живе без каталогу) ===")
    removed = catalog.remove_exercise("Бокс")
    print(f"Каталог після видалення: {catalog.list_exercises()}")
    print(f"Об'єкт вправи все ще існує: {removed}")

    boxing_workout = Workout("Бокс вдома", weight_kg=65)
    boxing_workout.add_part("Основна частина").add_exercise(removed, duration_min=30)
    print(f"Калорії тренування з видаленою вправою: {boxing_workout.get_total_calories()} ккал")

    catalog.remove_exercise("Йога")
    print(f"Калорії ранкового тренування після видалення 'Йога' з каталогу: "
          f"{workout.get_total_calories()} ккал")

    try:
        catalog.remove_exercise("Йога")
    except ValueError as e:
        print(f"Очікувана помилка (вправу вже видалено): {e}")

    print("\nВсі тести виконано успішно!")


if __name__ == "__main__":
    run_test()
