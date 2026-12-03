import os
import tempfile
import unittest
from food_product import FoodProduct
from dish import Dish
from beverage_product import BeverageProduct
from meal import Meal


class TestMeal(unittest.TestCase):

    def setUp(self) -> None:
        self.meal = Meal("Сніданок")

        self.banana = FoodProduct(
            name="Банан",
            calories_per_100g=89.0,
            protein_per_100g=1.1,
            fat_per_100g=0.3,
            carbs_per_100g=22.8,
        )

        self.milk = BeverageProduct(
            name="Молоко",
            calories_per_100ml=64.0,
            protein_per_100ml=3.2,
            fat_per_100ml=3.6,
            carbs_per_100ml=4.8,
            is_carbonated=False,
        )

        eggs = FoodProduct("Яйця", 236.0, 16.8, 18.4, 1.2)
        self.omelet = Dish("Омлет")
        self.omelet.add_ingredient(eggs, 100.0)       # 236.0 ккал
        self.omelet.add_ingredient(self.milk, 100.0)  # 64.0 ккал -> разом 300.0 ккал / 200 г

    def test_init_valid_and_invalid_name(self) -> None:
        self.assertEqual(self.meal.get_name(), "Сніданок")
        with self.assertRaises(ValueError):
            Meal("")
        with self.assertRaises(ValueError):
            Meal("   ")

    def test_add_item_polymorphic_subclasses(self) -> None:
        self.meal.add_item(self.banana, 150.0)
        self.meal.add_item(self.omelet, 100.0)
        self.meal.add_item(self.milk, 200.0)
        self.assertEqual(self.meal.get_items_count(), 3)

    def test_add_item_invalid_type_or_weight(self) -> None:
        class InvalidItem:
            pass

        with self.assertRaises(TypeError):
            self.meal.add_item("рядок", 100.0)
        with self.assertRaises(TypeError):
            self.meal.add_item(InvalidItem(), 100.0)
        with self.assertRaises(ValueError):
            self.meal.add_item(self.banana, 0.0)

    def test_remove_item(self) -> None:
        self.meal.add_item(self.banana, 150.0)
        self.meal.add_item(self.omelet, 100.0)

        self.assertTrue(self.meal.remove_item("Банан"))
        self.assertEqual(self.meal.get_items_count(), 1)
        self.assertFalse(self.meal.remove_item("Яблуко"))

    def test_search_and_sort(self) -> None:
        self.meal.add_item(self.banana, 150.0)  # 133.5 ккал
        self.meal.add_item(self.omelet, 100.0)  # 150.0 ккал
        self.meal.add_item(self.milk, 200.0)    # 128.0 ккал

        results = self.meal.search_items_by_name("бан")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["name"], "Банан")

        sorted_desc = self.meal.get_sorted_items_by_calories(reverse=True)
        self.assertEqual(sorted_desc[0]["name"], "Омлет")
        self.assertEqual(sorted_desc[1]["name"], "Банан")
        self.assertEqual(sorted_desc[2]["name"], "Молоко")

    def test_total_nutrition(self) -> None:
        self.meal.add_item(self.banana, 150.0)
        self.meal.add_item(self.omelet, 100.0)
        self.meal.add_item(self.milk, 200.0)
        self.assertEqual(self.meal.get_total_calories(), 411.5)

    def test_save_and_load_json(self) -> None:
        self.meal.add_item(self.banana, 150.0)
        self.meal.add_item(self.omelet, 100.0)
        self.meal.add_item(self.milk, 200.0)

        with tempfile.NamedTemporaryFile(suffix=".json", delete=False) as tmp:
            temp_path = tmp.name

        try:
            self.meal.save_to_json(temp_path)
            loaded_meal = Meal.load_from_json(temp_path)

            self.assertEqual(loaded_meal.get_name(), "Сніданок")
            self.assertEqual(loaded_meal.get_items_count(), 3)
            self.assertEqual(
                loaded_meal.get_total_nutrition(),
                self.meal.get_total_nutrition(),
            )
        finally:
            if os.path.exists(temp_path):
                os.remove(temp_path)


if __name__ == "__main__":
    unittest.main()