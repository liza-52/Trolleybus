import unittest
from food_product import FoodProduct


class TestFoodProduct(unittest.TestCase):

    def setUp(self) -> None:
        self.product = FoodProduct(
            name="Banana",
            calories_per_100g=89.0,
            protein_per_100g=1.1,
            fat_per_100g=0.3,
            carbs_per_100g=22.8,
            servings={"1 шт": 120.0},
        )

    def test_create_and_getters(self) -> None:
        self.assertEqual(self.product.get_name(), "Banana")
        self.assertEqual(self.product.get_calories_per_100g(), 89.0)
        self.assertEqual(self.product.get_protein_per_100g(), 1.1)
        self.assertEqual(self.product.get_fat_per_100g(), 0.3)
        self.assertEqual(self.product.get_carbs_per_100g(), 22.8)
        self.assertEqual(self.product.get_servings(), {"1 шт": 120.0})

    def test_calculate_nutrition(self) -> None:
        expected_nutrition = {
            "calories": 133.5,
            "protein": 1.65,
            "fat": 0.45,
            "carbs": 34.2,
        }
        self.assertEqual(self.product.get_nutrition(150.0), expected_nutrition)

    def test_calculate_nutrition_by_serving(self) -> None:
        expected = {
            "calories": 213.6,
            "protein": 2.64,
            "fat": 0.72,
            "carbs": 54.72,
        }
        self.assertEqual(self.product.get_nutrition_by_serving("1 шт", 2), expected)

    def test_add_serving_and_errors(self) -> None:
        self.product.add_serving("половина", 60.0)
        self.assertEqual(self.product.get_servings()["половина"], 60.0)

        with self.assertRaises(ValueError):
            self.product.get_nutrition_by_serving("невідома")
        with self.assertRaises(ValueError):
            self.product.get_nutrition_by_serving("1 шт", 0)
        with self.assertRaises(ValueError):
            self.product.get_nutrition(-50.0)

    def test_to_dict(self) -> None:
        data = self.product.to_dict()
        self.assertEqual(data["type"], "FoodProduct")
        self.assertEqual(data["name"], "Banana")
        self.assertEqual(data["servings"], {"1 шт": 120.0})


if __name__ == "__main__":
    unittest.main()