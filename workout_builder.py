from exercise_catalog import ExerciseCatalog
from workout import Workout


class WorkoutBuilder:

    def __init__(self, catalog: ExerciseCatalog, workout_name: str, weight_kg: float) -> None:
        self.__catalog: ExerciseCatalog = catalog
        self.__workout_name: str = workout_name
        self.__weight_kg: float = weight_kg
        self.__workout: Workout = Workout(workout_name, weight_kg)
        self.__current_part = None

    def add_part(self, part_name: str) -> "WorkoutBuilder":
        self.__current_part = self.__workout.add_part(part_name)
        return self

    def add_exercise(self, exercise_name: str, duration_min: float) -> "WorkoutBuilder":
        if self.__current_part is None:
            raise ValueError("Спочатку додайте частину тренування!")

        exercise = self.__catalog.get_exercise(exercise_name)
        self.__current_part.add_exercise(exercise, duration_min)
        return self

    def build(self) -> Workout:
        if self.__workout.get_parts_count() == 0:
            raise ValueError("Тренування повинно мати хоча б одну частину!")

        for info in self.__workout.get_parts_info():
            if len(info["exercises"]) == 0:
                raise ValueError(f"Частина '{info['part']}' не має жодної вправи!")

        result = self.__workout
        self.__workout = Workout(self.__workout_name, self.__weight_kg)
        self.__current_part = None
        return result
