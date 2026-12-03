import json
from typing import Optional
from nutrition_item import NutritionItem
from nutrition_item_factory import NutritionItemFactory


class NutritionLibrary:
    """Бібліотека популярних продуктів, напоїв та готових страв."""

    def __init__(self) -> None:
        self.__items = {}

    def add_item(self, item: NutritionItem) -> None:
        if item is None:
            raise ValueError("Елемент бібліотеки не може бути None!")
        if not isinstance(item, NutritionItem):
            raise TypeError("Елемент повинен успадковувати NutritionItem!")

        key = item.get_name().lower()
        if key in self.__items:
            raise ValueError(f"Елемент з назвою '{item.get_name()}' вже є у бібліотеці!")

        self.__items[key] = item

    def remove_item(self, name: str) -> bool:
        if not name or not isinstance(name, str):
            return False

        key = name.strip().lower()
        if key in self.__items:
            del self.__items[key]
            return True
        return False

    def get_item(self, name: str) -> Optional[NutritionItem]:
        if not name or not isinstance(name, str):
            return None
        return self.__items.get(name.strip().lower())

    def get_items_count(self) -> int:
        return len(self.__items)

    def get_all_items(self) -> list:
        return list(self.__items.values())

    def search_by_name(self, query: str) -> list:
        if not query or not isinstance(query, str):
            return []

        search_str = query.strip().lower()
        return [
            item
            for item in self.__items.values()
            if search_str in item.get_name().lower()
        ]

    def filter_by_max_calories(self, max_calories_per_100: float) -> list:
        if max_calories_per_100 < 0:
            raise ValueError("Максимальна калорійність не може бути від'ємною!")

        return [
            item
            for item in self.__items.values()
            if item.get_nutrition_per_100()["calories"] <= max_calories_per_100
        ]

    def filter_by_min_protein(self, min_protein_per_100: float) -> list:
        if min_protein_per_100 < 0:
            raise ValueError("Мінімальний вміст білка не може бути від'ємним!")

        return [
            item
            for item in self.__items.values()
            if item.get_nutrition_per_100()["protein"] >= min_protein_per_100
        ]

    def filter_by_type(self, item_type: type) -> list:
        if not isinstance(item_type, type) or not issubclass(item_type, NutritionItem):
            raise TypeError("Тип фільтрації повинен бути підкласом NutritionItem!")

        return [
            item
            for item in self.__items.values()
            if isinstance(item, item_type)
        ]

    def get_sorted_by_calories(self, reverse: bool = False) -> list:
        return sorted(
            self.__items.values(),
            key=lambda item: item.get_nutrition_per_100()["calories"],
            reverse=reverse,
        )

    def to_dict(self) -> dict:
        return {
            "items": [item.to_dict() for item in self.__items.values()]
        }

    @classmethod
    def from_dict(cls, data: dict) -> "NutritionLibrary":
        if not isinstance(data, dict):
            raise ValueError("Некоректні дані для відновлення NutritionLibrary!")

        library = cls()
        for item_data in data.get("items", []):
            item = NutritionItemFactory.from_dict(item_data)
            library.add_item(item)
        return library

    def save_to_json(self, filename: str) -> None:
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(self.to_dict(), f, ensure_ascii=False, indent=4)

    @classmethod
    def load_from_json(cls, filename: str) -> "NutritionLibrary":
        with open(filename, "r", encoding="utf-8") as f:
            data = json.load(f)
        return cls.from_dict(data)