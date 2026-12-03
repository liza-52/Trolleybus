from typing import Optional
from nutrition_item import NutritionItem


class FoodProduct(NutritionItem):

    VALID_UNITS = ("g", "ml")

    def __init__(
        self,
        name: str,
        calories_per_100: float,
        protein_per_100: float,
        fat_per_100: float,
        carbs_per_100: float,
        unit: str = "g",
        density_g_per_ml: float = 1.0,
        is_carbonated: bool = False,
        servings: Optional[dict] = None,
    ) -> None:
        if not name or not isinstance(name, str) or not name.strip():
            raise ValueError("Назва продукту не може бути порожньою!")

        if (
            calories_per_100 < 0
            or protein_per_100 < 0
            or fat_per_100 < 0
            or carbs_per_100 < 0
        ):
            raise ValueError("Харчова цінність не може бути від'ємною!")

        if not isinstance(unit, str) or unit.strip().lower() not in self.VALID_UNITS:
            raise ValueError("Одиниця виміру має бути 'g' або 'ml'!")

        if density_g_per_ml <= 0:
            raise ValueError("Густина продукту має бути більшою за 0!")

        self.__name = name.strip()
        self.__calories_per_100 = float(calories_per_100)
        self.__protein_per_100 = float(protein_per_100)
        self.__fat_per_100 = float(fat_per_100)
        self.__carbs_per_100 = float(carbs_per_100)
        self.__unit = unit.strip().lower()
        self.__density_g_per_ml = float(density_g_per_ml)
        self.__is_carbonated = bool(is_carbonated)
        self.__servings = {}

        if servings is not None:
            if not isinstance(servings, dict):
                raise TypeError("Порції повинні бути словником {назва: кількість_в_г_або_мл}!")
            for serving_name, amount in servings.items():
                self.add_serving(serving_name, amount)

    def get_name(self) -> str:
        return self.__name

    def get_unit(self) -> str:
        return self.__unit

    def get_calories_per_100(self) -> float:
        return self.__calories_per_100

    def get_protein_per_100(self) -> float:
        return self.__protein_per_100

    def get_fat_per_100(self) -> float:
        return self.__fat_per_100

    def get_carbs_per_100(self) -> float:
        return self.__carbs_per_100

    def get_density_g_per_ml(self) -> float:
        return self.__density_g_per_ml

    def is_carbonated(self) -> bool:
        return self.__is_carbonated

    def get_servings(self) -> dict:
        return dict(self.__servings)

    def add_serving(self, serving_name: str, amount: float) -> None:
        if not serving_name or not isinstance(serving_name, str) or not serving_name.strip():
            raise ValueError("Назва порції не може бути порожньою!")
        if amount <= 0:
            raise ValueError("Розмір стандартної порції має бути більшим за 0!")
        self.__servings[serving_name.strip()] = float(amount)

    def get_nutrition(self, amount: float) -> dict:
        if amount <= 0:
            raise ValueError("Кількість продукту має бути більшою за 0!")

        factor = amount / 100.0
        return {
            "calories": round(self.__calories_per_100 * factor, 2),
            "protein": round(self.__protein_per_100 * factor, 2),
            "fat": round(self.__fat_per_100 * factor, 2),
            "carbs": round(self.__carbs_per_100 * factor, 2),
        }

    def get_nutrition_by_weight(self, weight_grams: float) -> dict:
        """Рахує КБЖВ по вазі в грамах (для 'ml' переводить грами в мілілітри через густину)."""
        if weight_grams <= 0:
            raise ValueError("Вага порції має бути більшою за 0 г!")

        if self.__unit == "ml":
            volume_ml = weight_grams / self.__density_g_per_ml
            return self.get_nutrition(volume_ml)
        return self.get_nutrition(weight_grams)

    def get_nutrition_by_serving(self, serving_name: str, count: float = 1.0) -> dict:
        if not serving_name or not isinstance(serving_name, str) or serving_name.strip() not in self.__servings:
            raise ValueError(f"Невідома порція '{serving_name}' для продукту '{self.__name}'!")
        if count <= 0:
            raise ValueError("Кількість порцій має бути більшою за 0!")

        total_amount = self.__servings[serving_name.strip()] * count
        return self.get_nutrition(total_amount)

    def to_dict(self) -> dict:
        return {
            "type": "FoodProduct",
            "name": self.__name,
            "calories_per_100": self.__calories_per_100,
            "protein_per_100": self.__protein_per_100,
            "fat_per_100": self.__fat_per_100,
            "carbs_per_100": self.__carbs_per_100,
            "unit": self.__unit,
            "density_g_per_ml": self.__density_g_per_ml,
            "is_carbonated": self.__is_carbonated,
            "servings": dict(self.__servings),
        }