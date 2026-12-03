from nutrition_item import NutritionItem
from food_product import FoodProduct
from dish import Dish


class NutritionItemFactory:
    """Відновлення об'єктів ієрархії NutritionItem зі словника."""

    @staticmethod
    def from_dict(item_data: dict) -> NutritionItem:
        if not isinstance(item_data, dict):
            raise ValueError("Дані елемента повинні бути словником!")

        item_type = item_data.get("type")

        if item_type == "FoodProduct":
            return FoodProduct(
                name=item_data["name"],
                calories_per_100=item_data["calories_per_100"],
                protein_per_100=item_data["protein_per_100"],
                fat_per_100=item_data["fat_per_100"],
                carbs_per_100=item_data["carbs_per_100"],
                unit=item_data.get("unit", "g"),
                density_g_per_ml=item_data.get("density_g_per_ml", 1.0),
                is_carbonated=item_data.get("is_carbonated", False),
                servings=item_data.get("servings"),
            )

        if item_type == "Dish":
            dish = Dish(
                name=item_data["name"],
                cooked_weight_grams=item_data.get("cooked_weight_grams"),
            )
            for ing in item_data.get("ingredients", []):
                ing_item = NutritionItemFactory.from_dict(ing["item"])
                dish.add_ingredient(ing_item, ing["amount"])
            return dish

        raise ValueError(f"Невідомий тип харчового елемента: {item_type}")