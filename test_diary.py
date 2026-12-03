from food_product import FoodProduct
from dish import Dish
from beverage_product import BeverageProduct
from meal import Meal
from exercise_catalog import ExerciseCatalog
from workout_builder import WorkoutBuilder
from diary import Diary
from diary_patterns import WeightLossStrategy, MuscleGainStrategy, MaintenanceStrategy


def run_test():
    apple = FoodProduct("Яблуко", calories_per_100g=52, protein_per_100g=0.3, fat_per_100g=0.2, carbs_per_100g=13.8)
    chicken = FoodProduct("Куряче філе", calories_per_100g=165, protein_per_100g=31.0, fat_per_100g=3.6, carbs_per_100g=0.0)
    oats = FoodProduct("Вівсяні пластівці", calories_per_100g=350, protein_per_100g=12.0, fat_per_100g=6.0, carbs_per_100g=60.0)
    oatmeal = Dish("Вівсянка з молоком", cooked_weight_grams=300)
    oatmeal.add_ingredient(oats, 100)
    juice = BeverageProduct("Апельсиновий сік", calories_per_100ml=45, protein_per_100ml=0.7, fat_per_100ml=0.2, carbs_per_100ml=10.4)

    breakfast = Meal("Сніданок")
    breakfast.add_item(apple, 200)
    breakfast.add_item(oatmeal, 250)
    breakfast.add_item(juice, 250)

    lunch = Meal("Обід")
    lunch.add_item(chicken, 300)

    light_dinner = Meal("Легка вечеря")
    light_dinner.add_item(apple, 150)

    catalog = ExerciseCatalog()
    for name, category, met in [
        ("Ранкова пробіжка", "кардіо", 9.8),
        ("Присідання зі штангою", "сила", 6.0),
        ("Розтяжка після тренування", "розтяжка", 2.5),
    ]:
        try:
            catalog.add_exercise(name, category, met=met)
        except ValueError:
            pass

    morning_run = (
        WorkoutBuilder(catalog, "Ранкове кардіо", weight_kg=70)
        .add_part("Основна пробіжка")
        .add_exercise("Ранкова пробіжка", 45)
        .build()
    )

    gym_session = (
        WorkoutBuilder(catalog, "Силове тренування", weight_kg=70)
        .add_part("Базові вправи")
        .add_exercise("Присідання зі штангою", 40)
        .add_part("Заминка")
        .add_exercise("Розтяжка після тренування", 15)
        .build()
    )

    print("=== 1. ДЕМОНСТРАЦІЯ ПАТЕРНУ OBSERVER (АВТОМАТИЧНІ СПОВІЩЕННЯ) ===")
    my_diary = Diary(goal_strategy=WeightLossStrategy(target_deficit=150), daily_limit_kcal=900)

    day1 = my_diary.get_or_create_entry("2026-12-01")
    day1.add_meal(breakfast)
    day1.add_meal(lunch)
    day1.add_workout(morning_run)
    day1.add_workout(gym_session)

    day2 = my_diary.get_or_create_entry("2026-12-02")
    day2.add_meal(light_dinner)
    day2.add_workout(morning_run)

    print("\n=== 2. ДЕМОНСТРАЦІЯ ПАТЕРНУ STRATEGY (ЗМІНА ЦІЛІ КОРИСТУВАЧА) ===")
    for strategy in [WeightLossStrategy(target_deficit=150), MuscleGainStrategy(), MaintenanceStrategy()]:
        my_diary.set_goal_strategy(strategy)
        evaluation = my_diary.evaluate_day_by_goal("2026-12-01")
        print(f"\nСтратегія: {evaluation['strategy']}")
        print(f"  Баланс за 2026-12-01: {evaluation['balance']} ккал | Статус: {evaluation['status']}")
        print(f"  Порада: {evaluation['advice']}")

    print("\n=== 3. ПОШУК, ФІЛЬТРАЦІЯ ТА СОРТУВАННЯ ===")
    active_days = my_diary.filter_entries_by_burned_calories(600)
    print(f"Дні, де спалено >= 600 ккал: {[d.get_date() for d in active_days]}")

    sorted_by_points = my_diary.get_sorted_entries(by="points", reverse=True)
    print(f"Сортування за бонусними балами: {[d.get_date() for d in sorted_by_points]}")

    print("\n" + my_diary.visualize_statistics())

    filename = "diary_data_lr4.json"
    my_diary.save_to_file(filename)

    restored_diary = Diary()
    restored_diary.load_from_file(filename)
    stats = restored_diary.get_statistics()
    print("\n=== 4. СТАТИСТИКА ПІСЛЯ ВІДНОВЛЕННЯ З JSON ===")
    print(f"Днів відновлено: {stats['total_days']}")
    print(f"Середньодобове споживання: {stats['avg_daily_consumed']} ккал (білок: {stats['avg_daily_protein']} г)")
    print(f"Середньодобові витрати: {stats['avg_daily_burned']} ккал")
    print(f"Загальна сума бонусних балів: {stats['total_bonus_points']}")


if __name__ == "__main__":
    run_test()
