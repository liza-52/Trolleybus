from typing import Optional
from nutrition_item import NutritionItem


class Dish(NutritionItem):

    def __init__(
        self,
        name: str,
        cooked_weight_grams: Optional[float] = None,
    ) -> None:
        if not name or not isinstance(name, str) or not name.strip():
            raise ValueError("Назва страви не може бути порожньою!")

        if cooked_weight_grams is not None and cooked_weight_grams <= 0:
            raise ValueError("Вага готової страви має бути більшою за 0!")

        self.__name = name.strip()
        self.__cooked_weight_grams = (
            float(cooked_weight_grams) if cooked_weight_grams is not None else None
        )
        self.__ingredients = []

    def get_name(self) -> str:
        return self.__name

    def set_cooked_weight(self, cooked_weight_grams: Optional[float]) -> None:
        if cooked_weight_grams is not None and cooked_weight_grams <= 0:
            raise ValueError("Вага готової страви має бути більшою за 0!")
        self.__cooked_weight_grams = (
            float(cooked_weight_grams) if cooked_weight_grams is not None else None
        )

    def get_cooked_weight_override(self) -> Optional[float]:
        return self.__cooked_weight_grams

    def _contains_item(self, target: "Dish") -> bool:
        if self is target:
            return True
        for entry in self.__ingredients:
            item = entry["item"]
            if isinstance(item, Dish) and item._contains_item(target):
                return True
        return False

    def add_ingredient(self, item: NutritionItem, amount: float) -> None:
        if item is None:
            raise ValueError("Інгредієнт не може бути None!")
        if not isinstance(item, NutritionItem):
            raise TypeError("Інгредієнт повинен успадковувати NutritionItem!")
        if amount <= 0:
            raise ValueError("Кількість інгредієнта має бути більшою за 0!")
        if isinstance(item, Dish) and item._contains_item(self):
            raise ValueError("Виявлено циклічну залежність: не можна вкласти страву саму в себе!")

        self.__ingredients.append({"item": item, "amount": float(amount)})

    def remove_ingredient(self, item_name: str) -> bool:
        if not item_name or not isinstance(item_name, str):
            return False

        target = item_name.strip().lower()
        for i, entry in enumerate(self.__ingredients):
            if entry["item"].get_name().lower() == target:
                self.__ingredients.pop(i)
                return True
        return False

    def get_ingredients_count(self) -> int:
        return len(self.__ingredients)

    def get_ingredients(self) -> list:
        return [
            {
                "name": entry["item"].get_name(),
                "amount": entry["amount"],
                "nutrition": entry["item"].get_nutrition(entry["amount"]),
            }
            for entry in self.__ingredients
        ]

    def get_raw_weight_grams(self) -> float:
        return round(sum(entry["amount"] for entry in self.__ingredients), 2)

    def get_total_weight_grams(self) -> float:
        if self.__cooked_weight_grams is not None:
            return self.__cooked_weight_grams
        return self.get_raw_weight_grams()

    def get_total_nutrition(self) -> dict:
        total = {"calories": 0.0, "protein": 0.0, "fat": 0.0, "carbs": 0.0}
        for entry in self.__ingredients:
            nutrition = entry["item"].get_nutrition(entry["amount"])
            total["calories"] += nutrition["calories"]
            total["protein"] += nutrition["protein"]
            total["fat"] += nutrition["fat"]
            total["carbs"] += nutrition["carbs"]

        return {
            "calories": round(total["calories"], 2),
            "protein": round(total["protein"], 2),
            "fat": round(total["fat"], 2),
            "carbs": round(total["carbs"], 2),
        }

    def get_total_calories(self) -> float:
        return self.get_total_nutrition()["calories"]

    def get_total_protein(self) -> float:
        return self.get_total_nutrition()["protein"]

    def get_total_fat(self) -> float:
        return self.get_total_nutrition()["fat"]

    def get_total_carbs(self) -> float:
        return self.get_total_nutrition()["carbs"]

    def get_calories_per_100g(self) -> float:
        total_weight = self.get_total_weight_grams()
        if total_weight <= 0:
            return 0.0
        return round((self.get_total_calories() / total_weight) * 100.0, 2)

    def get_nutrition_per_100(self) -> dict:
        if self.get_total_weight_grams() <= 0:
            return {"calories": 0.0, "protein": 0.0, "fat": 0.0, "carbs": 0.0}
        return self.get_nutrition(100.0)

    def get_macro_ratios(self) -> dict:
        total = self.get_total_nutrition()
        total_macros = total["protein"] + total["fat"] + total["carbs"]
        if total_macros == 0:
            return {"protein": 0.0, "fat": 0.0, "carbs": 0.0}

        return {
            "protein": round((total["protein"] / total_macros) * 100, 2),
            "fat": round((total["fat"] / total_macros) * 100, 2),
            "carbs": round((total["carbs"] / total_macros) * 100, 2),
        }

    def get_nutrition(self, serving_weight_grams: float) -> dict:
        if serving_weight_grams <= 0:
            raise ValueError("Вага порції має бути більшою за 0!")

        total_weight = self.get_total_weight_grams()
        if total_weight <= 0:
            raise ValueError("Страва не містить інгредієнтів для розрахунку!")

        total = self.get_total_nutrition()
        factor = serving_weight_grams / total_weight
        return {
            "calories": round(total["calories"] * factor, 2),
            "protein": round(total["protein"] * factor, 2),
            "fat": round(total["fat"] * factor, 2),
            "carbs": round(total["carbs"] * factor, 2),
        }

    def to_dict(self) -> dict:
        return {
            "type": "Dish",
            "name": self.__name,
            "cooked_weight_grams": self.__cooked_weight_grams,
            "ingredients": [
                {
                    "item": entry["item"].to_dict(),
                    "amount": entry["amount"],
                }
                for entry in self.__ingredients
            ],
        }