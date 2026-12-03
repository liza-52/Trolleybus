import unittest
from food_product import FoodProduct
from beverage_product import BeverageProduct
from dish import Dish


class TestDish(unittest.TestCase):

    def setUp(self) -> None:
        self.egg = FoodProduct("Egg", 155.0, 13.0, 11.0, 1.1)
        self.milk = BeverageProduct("Milk", 64.0, 3.2, 3.6, 4.8)

        self.dish = Dish("Omelet")
        self.dish.add_ingredient(self.egg, 100.0)
        self.dish.add_ingredient(self.milk, 100.0)

    def test_composite_totals(self) -> None:
        self.assertEqual(self.dish.get_name(), "Omelet")
        self.assertEqual(self.dish.get_ingredients_count(), 2)
        self.assertEqual(self.dish.get_raw_weight_grams(), 200.0)
        self.assertEqual(self.dish.get_total_weight_grams(), 200.0)
        self.assertEqual(self.dish.get_total_calories(), 219.0)
        self.assertEqual(self.dish.get_total_protein(), 16.2)
        self.assertEqual(self.dish.get_total_fat(), 14.6)
        self.assertEqual(self.dish.get_total_carbs(), 5.9)
        self.assertEqual(self.dish.get_calories_per_100g(), 109.5)

    def test_nutrition_per_serving(self) -> None:
        expected = {
            "calories": 109.5,
            "protein": 8.1,
            "fat": 7.3,
            "carbs": 2.95,
        }
        self.assertEqual(self.dish.get_nutrition(100.0), expected)

    def test_cooked_weight_override(self) -> None:
        # Після смаження випарувалось 50 г води: вага стала 150 г, але калорії ті самі (219)
        self.dish.set_cooked_weight(150.0)
        self.assertEqual(self.dish.get_raw_weight_grams(), 200.0)
        self.assertEqual(self.dish.get_total_weight_grams(), 150.0)
        self.assertEqual(self.dish.get_total_calories(), 219.0)
        self.assertEqual(self.dish.get_calories_per_100g(), 146.0)

        expected_half = {
            "calories": 109.5,
            "protein": 8.1,
            "fat": 7.3,
            "carbs": 2.95,
        }
        self.assertEqual(self.dish.get_nutrition(75.0), expected_half)

    def test_nested_dish_composite(self) -> None:
        cheese = FoodProduct("Cheese", 350.0, 25.0, 28.0, 2.0)
        sauce = Dish("Cheese Sauce")
        sauce.add_ingredient(cheese, 50.0)  # 175.0 ккал

        breakfast = Dish("Omelet with Sauce")
        breakfast.add_ingredient(self.dish, 200.0)  # 219.0 ккал
        breakfast.add_ingredient(sauce, 50.0)       # 175.0 ккал

        self.assertEqual(breakfast.get_total_weight_grams(), 250.0)
        self.assertEqual(breakfast.get_total_calories(), 394.0)

    def test_cycle_prevention(self) -> None:
        with self.assertRaises(ValueError):
            self.dish.add_ingredient(self.dish, 50.0)

        dish_a = Dish("A")
        dish_b = Dish("B")
        dish_a.add_ingredient(dish_b, 50.0)
        with self.assertRaises(ValueError):
            dish_b.add_ingredient(dish_a, 50.0)

    def test_remove_ingredient(self) -> None:
        removed = self.dish.remove_ingredient("Milk")
        self.assertTrue(removed)
        self.assertEqual(self.dish.get_ingredients_count(), 1)
        self.assertEqual(self.dish.get_total_calories(), 155.0)
        self.assertFalse(self.dish.remove_ingredient("Sugar"))

    def test_macro_ratios(self) -> None:
        product = FoodProduct("Mix", 200.0, 20.0, 20.0, 10.0)
        balanced_dish = Dish("Balanced")
        balanced_dish.add_ingredient(product, 100.0)

        ratios = balanced_dish.get_macro_ratios()
        self.assertEqual(ratios["protein"], 40.0)
        self.assertEqual(ratios["fat"], 40.0)
        self.assertEqual(ratios["carbs"], 20.0)

    def test_empty_dish_behavior(self) -> None:
        empty = Dish("Empty")
        self.assertEqual(empty.get_calories_per_100g(), 0.0)
        self.assertEqual(
            empty.get_nutrition_per_100(),
            {"calories": 0.0, "protein": 0.0, "fat": 0.0, "carbs": 0.0},
        )
        with self.assertRaises(ValueError):
            empty.get_nutrition(100.0)


if __name__ == "__main__":
    unittest.main()