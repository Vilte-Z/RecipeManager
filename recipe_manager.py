import json
from abc import ABC, abstractmethod
from enum import Enum

class Dietary(Enum):
    VEGETARIAN = "vegetarian"
    VEGAN = "vegan"
    GLUTEN_FREE = "gluten_free"
    DAIRY_FREE = "dairy_free"
    NONE = "none"

class Recipe:
    def __init__(self, name, ingredients, instructions, dietary):
        self._name = name
        self._ingredients = ingredients
        self._instructions = instructions
        self._dietary = dietary

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        self._name = value

    @property
    def ingredients(self):
        return self._ingredients

    @ingredients.setter
    def ingredients(self, value):
        self._ingredients = value

    @property
    def instructions(self):
        return self._instructions

    @instructions.setter
    def instructions(self, value):
        self._instructions = value

    @property
    def dietary(self):
        return self._dietary

    @dietary.setter
    def dietary(self, value):
        self._dietary = value

    def to_dict(self):
        return {
            'name': self.name,
            'ingredients': self.ingredients,
            'instructions': self.instructions,
            'dietary': self.dietary.value
        }

class FileHandler(ABC):
    @abstractmethod
    def save(self, data, filename):
        pass

    @abstractmethod
    def load(self, filename):
        pass

class JSONFileHandler(FileHandler):
    def save(self, data, filename):
        with open(filename, 'w') as f:
            json.dump(data, f, indent=4)

    def load(self, filename):
        try:
            with open(filename, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            return []

class RecipeManager:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._recipes = []
            cls._instance._file_handler = JSONFileHandler()
        return cls._instance

    def add_recipe(self, recipe):
        self._recipes.append(recipe)

    def remove_recipe(self, recipe_name):
        self._recipes = [r for r in self._recipes if r.name != recipe_name]

    def get_recipe(self, recipe_name):
        for recipe in self._recipes:
            if recipe.name == recipe_name:
                return recipe
        return None

    def filter_by_dietary(self, dietary):
        return [recipe for recipe in self._recipes if recipe.dietary == dietary]

    def save_to_file(self, filename):
        data = [recipe.to_dict() for recipe in self._recipes]
        self._file_handler.save(data, filename)

    def load_from_file(self, filename):
        data = self._file_handler.load(filename)
        self._recipes = []
        for item in data:
            dietary = Dietary(item['dietary'])
            recipe = Recipe(
                item['name'],
                item['ingredients'],
                item['instructions'],
                dietary
            )
            self._recipes.append(recipe)

class MealPlanner:
    def __init__(self):
        self._meal_plan = {}

    def add_meal(self, date, meal_type, recipe):
        if date not in self._meal_plan:
            self._meal_plan[date] = {}
        self._meal_plan[date][meal_type] = recipe

    def get_meal_plan(self, date):
        return self._meal_plan.get(date, {})

    def remove_meal(self, date, meal_type):
        if date in self._meal_plan and meal_type in self._meal_plan[date]:
            del self._meal_plan[date][meal_type]