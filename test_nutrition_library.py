import os
import tempfile
import unittest
from food_product import FoodProduct
from dish import Dish
from nutrition_library import NutritionLibrary


class TestNutritionLibrary(unittest.TestCase):

    def setUp(self) -> None:
        self.library = NutritionLibrary()

        self.chicken = FoodProduct("Куряче філе", 110.0, 23.0, 1.5, 0.0)
        self.apple = FoodProduct("Яблуко", 52.0, 0.3, 0.2, 14.0, servings={"1 шт": 180.0})
        self.milk = FoodProduct("Молоко", 64.0, 3.2, 3.6, 4.8, unit="ml", density_g_per_ml=1.03)

        self.salad = Dish("Курячий салат")
        self.salad.add_ingredient(self.chicken, 150.0)
        self.salad.add_ingredient(self.apple, 50.0)

        self.library.add_item(self.chicken)
        self.library.add_item(self.apple)
        self.library.add_item(self.milk)
        self.library.add_item(self.salad)

    def test_add_get_remove(self) -> None:
        self.assertEqual(self.library.get_items_count(), 4)
        self.assertIsNotNone(self.library.get_item("яблуко"))

        with self.assertRaises(ValueError):
            self.library.add_item(FoodProduct("ЯБЛУКО", 50.0, 0.0, 0.0, 12.0))

        self.assertTrue(self.library.remove_item("Молоко"))
        self.assertEqual(self.library.get_items_count(), 3)
        self.assertFalse(self.library.remove_item("Немає"))

    def test_search_and_filters(self) -> None:
        by_name = self.library.search_by_name("кур")
        self.assertEqual(len(by_name), 2)

        low_cal = self.library.filter_by_max_calories(70.0)
        names_low = {item.get_name() for item in low_cal}
        self.assertEqual(names_low, {"Яблуко", "Молоко"})

        high_prot = self.library.filter_by_min_protein(15.0)
        names_prot = {item.get_name() for item in high_prot}
        self.assertEqual(names_prot, {"Куряче філе", "Курячий салат"})

        dishes_only = self.library.filter_by_type(Dish)
        self.assertEqual(len(dishes_only), 1)
        self.assertEqual(dishes_only[0].get_name(), "Курячий салат")

        products_only = self.library.filter_by_type(FoodProduct)
        self.assertEqual(len(products_only), 3)

    def test_sort_by_calories(self) -> None:
        sorted_items = self.library.get_sorted_by_calories(reverse=False)
        self.assertEqual(sorted_items[0].get_name(), "Яблуко")
        self.assertEqual(sorted_items[-1].get_name(), "Куряче філе")

    def test_save_and_load_json(self) -> None:
        with tempfile.NamedTemporaryFile(suffix=".json", delete=False) as tmp:
            temp_path = tmp.name

        try:
            self.library.save_to_json(temp_path)
            loaded = NutritionLibrary.load_from_json(temp_path)

            self.assertEqual(loaded.get_items_count(), 4)
            loaded_salad = loaded.get_item("Курячий салат")
            self.assertIsInstance(loaded_salad, Dish)
            self.assertEqual(
                loaded_salad.get_total_nutrition(),
                self.salad.get_total_nutrition(),
            )
        finally:
            if os.path.exists(temp_path):
                os.remove(temp_path)


if __name__ == "__main__":
    unittest.main()