from abc import ABC, abstractmethod


class NutritionItem(ABC):

    @abstractmethod
    def get_name(self) -> str:
        pass

    @abstractmethod
    def get_nutrition(self, amount: float) -> dict:
        pass

    @abstractmethod
    def to_dict(self) -> dict:
        pass

    def get_nutrition_per_100(self) -> dict:
        """Повертає КБЖВ у розрахунку на 100 базових одиниць (г або мл)."""
        return self.get_nutrition(100.0)