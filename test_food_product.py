import unittest
from food_product import FoodProduct


class TestFoodProduct(unittest.TestCase):

    def setUp(self) -> None:
        self.banana = FoodProduct(
            name="Banana",
            calories_per_100=89.0,
            protein_per_100=1.1,
            fat_per_100=0.3,
            carbs_per_100=22.8,
            unit="g",
            servings={"1 шт": 120.0},
        )
        self.milk = FoodProduct(
            name="Milk",
            calories_per_100=64.0,
            protein_per_100=3.2,
            fat_per_100=3.6,
            carbs_per_100=4.8,
            unit="ml",
            density_g_per_ml=1.03,
            is_carbonated=False,
        )

    def test_create_and_getters(self) -> None:
        self.assertEqual(self.banana.get_name(), "Banana")
        self.assertEqual(self.banana.get_unit(), "g")
        self.assertEqual(self.banana.get_calories_per_100(), 89.0)
        self.assertEqual(self.banana.get_protein_per_100(), 1.1)
        self.assertEqual(self.banana.get_fat_per_100(), 0.3)
        self.assertEqual(self.banana.get_carbs_per_100(), 22.8)
        self.assertEqual(self.banana.get_servings(), {"1 шт": 120.0})

        self.assertEqual(self.milk.get_unit(), "ml")
        self.assertEqual(self.milk.get_density_g_per_ml(), 1.03)
        self.assertFalse(self.milk.is_carbonated())

    def test_carbonated_drink(self) -> None:
        cola = FoodProduct("Cola", 42.0, 0.0, 0.0, 10.6, unit="ml", is_carbonated=True)
        self.assertTrue(cola.is_carbonated())
        self.assertEqual(cola.get_nutrition(250.0)["calories"], 105.0)

    def test_calculate_nutrition(self) -> None:
        expected_banana = {
            "calories": 133.5,
            "protein": 1.65,
            "fat": 0.45,
            "carbs": 34.2,
        }
        self.assertEqual(self.banana.get_nutrition(150.0), expected_banana)

        expected_milk = {
            "calories": 160.0,
            "protein": 8.0,
            "fat": 9.0,
            "carbs": 12.0,
        }
        self.assertEqual(self.milk.get_nutrition(250.0), expected_milk)

    def test_calculate_nutrition_by_weight_with_density(self) -> None:
        # 103.0 г молока при густині 1.03 г/мл = 100.0 мл
        expected = {
            "calories": 64.0,
            "protein": 3.2,
            "fat": 3.6,
            "carbs": 4.8,
        }
        self.assertEqual(self.milk.get_nutrition_by_weight(103.0), expected)
        self.assertEqual(self.banana.get_nutrition_by_weight(150.0), self.banana.get_nutrition(150.0))

    def test_calculate_nutrition_by_serving(self) -> None:
        expected = {
            "calories": 213.6,
            "protein": 2.64,
            "fat": 0.72,
            "carbs": 54.72,
        }
        self.assertEqual(self.banana.get_nutrition_by_serving("1 шт", 2), expected)

    def test_invalid_inputs_raise_errors(self) -> None:
        with self.assertRaises(ValueError):
            FoodProduct("", 50.0, 1.0, 0.0, 10.0)
        with self.assertRaises(ValueError):
            FoodProduct("Bad", -1.0, 1.0, 0.0, 10.0)
        with self.assertRaises(ValueError):
            FoodProduct("BadUnit", 50.0, 1.0, 0.0, 10.0, unit="kg")
        with self.assertRaises(ValueError):
            FoodProduct("ZeroDensity", 50.0, 1.0, 0.0, 10.0, unit="ml", density_g_per_ml=0.0)
        with self.assertRaises(ValueError):
            self.banana.get_nutrition(-50.0)
        with self.assertRaises(ValueError):
            self.milk.get_nutrition_by_weight(0.0)
        with self.assertRaises(ValueError):
            self.banana.get_nutrition_by_serving("невідома")

    def test_to_dict(self) -> None:
        data = self.milk.to_dict()
        self.assertEqual(data["type"], "FoodProduct")
        self.assertEqual(data["unit"], "ml")
        self.assertEqual(data["density_g_per_ml"], 1.03)
        self.assertFalse(data["is_carbonated"])


if __name__ == "__main__":
    unittest.main()