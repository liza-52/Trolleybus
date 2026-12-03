from abc import ABC, abstractmethod
from achievements import Achievement


class GoalStrategy(ABC):
    @abstractmethod
    def get_name(self) -> str:
        pass

    @abstractmethod
    def evaluate_day(self, entry) -> dict:
        pass


class WeightLossStrategy(GoalStrategy):
    def __init__(self, target_deficit: float = 300.0) -> None:
        self.__target_deficit = float(target_deficit)

    def get_name(self) -> str:
        return "Схуднення (дефіцит калорій)"

    def evaluate_day(self, entry) -> dict:
        balance = entry.get_daily_balance()
        if balance <= -self.__target_deficit:
            status = "Ціль досягнуто"
            advice = "Чудовий дефіцит калорій, прогрес йде за планом."
        elif balance <= 0:
            status = "Близько до цілі"
            advice = "Є невеликий дефіцит, але варто додати трохи активності."
        else:
            status = "Перевищення норми"
            advice = "Калорій спожито більше, ніж витрачено. Зменшіть порції або додайте кардіо."

        return {
            "strategy": self.get_name(),
            "balance": balance,
            "status": status,
            "advice": advice,
        }


class MuscleGainStrategy(GoalStrategy):
    def __init__(self, min_surplus: float = 200.0, min_protein_g: float = 90.0) -> None:
        self.__min_surplus = float(min_surplus)
        self.__min_protein_g = float(min_protein_g)

    def get_name(self) -> str:
        return "Набір м'язової маси"

    def evaluate_day(self, entry) -> dict:
        balance = entry.get_daily_balance()
        protein = entry.get_consumed_nutrition()["protein"]

        if balance >= self.__min_surplus and protein >= self.__min_protein_g:
            status = "Ціль досягнуто"
            advice = "Ідеальний баланс: є профіцит калорій і достатньо білка для росту м'язів."
        elif protein < self.__min_protein_g:
            status = "Нестача білка"
            advice = f"Додайте білкових продуктів (потрібно мінімум {self.__min_protein_g} г, зараз {protein} г)."
        else:
            status = "Недостатній профіцит"
            advice = "Збільште калорійність раціону для стабільного набору маси."

        return {
            "strategy": self.get_name(),
            "balance": balance,
            "protein": protein,
            "status": status,
            "advice": advice,
        }


class MaintenanceStrategy(GoalStrategy):
    def __init__(self, tolerance_kcal: float = 200.0) -> None:
        self.__tolerance_kcal = float(tolerance_kcal)

    def get_name(self) -> str:
        return "Підтримка поточної форми"

    def evaluate_day(self, entry) -> dict:
        balance = entry.get_daily_balance()
        if abs(balance) <= self.__tolerance_kcal:
            status = "В межах норми"
            advice = "Баланс калорій стабільний, вага залишатиметься незмінною."
        elif balance > self.__tolerance_kcal:
            status = "Невеликий профіцит"
            advice = "Калорій трохи більше за витрати, завтра варто зробити легке тренування."
        else:
            status = "Невеликий дефіцит"
            advice = "Витрачено більше, ніж спожито, не забувайте про відновлення."

        return {
            "strategy": self.get_name(),
            "balance": balance,
            "status": status,
            "advice": advice,
        }


class DiaryObserver(ABC):
    @abstractmethod
    def update(self, entry, event_type: str) -> None:
        pass


class AchievementObserver(DiaryObserver):
    def __init__(self, achievements: list[Achievement]) -> None:
        self.__achievements = achievements
        self.__unlocked_by_date: dict[str, set[str]] = {}
        self.__notifications: list[str] = []

    def update(self, entry, event_type: str) -> None:
        date = entry.get_date()
        if date not in self.__unlocked_by_date:
            self.__unlocked_by_date[date] = set()

        for ach in self.__achievements:
            if ach.is_unlocked(entry) and ach.get_name() not in self.__unlocked_by_date[date]:
                self.__unlocked_by_date[date].add(ach.get_name())
                msg = f"[СПОСТЕРІГАЧ | {date}] Нове досягнення після '{event_type}': {ach}"
                self.__notifications.append(msg)
                print(msg)

    def get_notifications(self) -> list[str]:
        return list(self.__notifications)


class CalorieLimitObserver(DiaryObserver):
    def __init__(self, daily_limit_kcal: float = 2500.0) -> None:
        self.__daily_limit_kcal = float(daily_limit_kcal)
        self.__warned_dates: set[str] = set()

    def update(self, entry, event_type: str) -> None:
        if event_type != "add_meal":
            return

        date = entry.get_date()
        consumed = entry.get_consumed_calories()
        if consumed > self.__daily_limit_kcal and date not in self.__warned_dates:
            self.__warned_dates.add(date)
            print(
                f"[СПОСТЕРІГАЧ | {date}] Увага! Перевищено денний ліміт калорій "
                f"({consumed} / {self.__daily_limit_kcal} ккал)."
            )
