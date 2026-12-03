from nutrition_item import NutritionItem
from food_product import FoodProduct
from beverage_product import BeverageProduct
from dish import Dish


class NutritionItemFactory:
    """Фабрика для відновлення об'єктів ієрархії NutritionItem зі словника."""

    @staticmethod
    def from_dict(item_data: dict) -> NutritionItem:
        if not isinstance(item_data, dict):
            raise ValueError("Дані елемента повинні бути словником!")

        item_type = item_data.get("type")

        if item_type == "FoodProduct":
            return FoodProduct(
                name=item_data["name"],
                calories_per_100g=item_data["calories_per_100g"],
                protein_per_100g=item_data["protein_per_100g"],
                fat_per_100g=item_data["fat_per_100g"],
                carbs_per_100g=item_data["carbs_per_100g"],
                servings=item_data.get("servings"),
            )

        if item_type == "BeverageProduct":
            return BeverageProduct(
                name=item_data["name"],
                calories_per_100ml=item_data["calories_per_100ml"],
                protein_per_100ml=item_data.get("protein_per_100ml", 0.0),
                fat_per_100ml=item_data.get("fat_per_100ml", 0.0),
                carbs_per_100ml=item_data.get("carbs_per_100ml", 0.0),
                is_carbonated=item_data.get("is_carbonated", False),
                density_g_per_ml=item_data.get("density_g_per_ml", 1.0),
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