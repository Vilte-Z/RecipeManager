import unittest
from recipe_manager import Recipe, RecipeManager, Dietary

class TestRecipeManager(unittest.TestCase):
    def setUp(self):
        self.manager = RecipeManager()
        self.recipe = Recipe("Test Salad", ["Lettuce", "Tomato"], "Mix ingredients", Dietary.VEGETARIAN)

    def test_add_recipe(self):
        self.manager.add_recipe(self.recipe)
        self.assertIn(self.recipe, self.manager._recipes)

    def test_remove_recipe(self):
        self.manager.add_recipe(self.recipe)
        self.manager.remove_recipe("Test Salad")
        self.assertNotIn(self.recipe, self.manager._recipes)

    def test_filter_recipes(self):
        self.manager.add_recipe(self.recipe)
        filtered = self.manager.filter_by_dietary(Dietary.VEGETARIAN)
        self.assertEqual(len(filtered), 1)

if __name__ == "__main__":
    unittest.main()