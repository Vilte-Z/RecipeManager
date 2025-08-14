from recipe_manager import Recipe, RecipeManager, MealPlanner, Dietary

def main():
    manager = RecipeManager()
    meal_planner = MealPlanner()
    
    # Load existing recipes
    manager.load_from_file("recipes.json")
    
    while True:
        print("\nRecipe Manager & Meal Planner")
        print("1. Add Recipe")
        print("2. List Recipes")
        print("3. Filter by Dietary")
        print("4. Plan Meal")
        print("5. Exit")
        
        choice = input("Enter choice: ")
        
        if choice == "1":
            name = input("Recipe name: ")
            ingredients = input("Ingredients (comma-separated): ").split(',')
            instructions = input("Instructions: ")
            dietary = Dietary(input("Dietary (vegetarian/vegan/gluten_free/dairy_free/none): "))
            
            recipe = Recipe(name, ingredients, instructions, dietary)
            manager.add_recipe(recipe)
            manager.save_to_file("recipes.json")
            
        elif choice == "2":
            for recipe in manager._recipes:
                print(f"\n{recipe.name} ({recipe.dietary.value})")
                print("Ingredients:", ', '.join(recipe.ingredients))
                print("Instructions:", recipe.instructions)
                
        elif choice == "3":
            dietary = Dietary(input("Enter dietary filter: "))
            filtered = manager.filter_by_dietary(dietary)
            for recipe in filtered:
                print(f"- {recipe.name}")
                
        elif choice == "4":
            date = input("Enter date (YYYY-MM-DD): ")
            meal_type = input("Meal type (Breakfast/Lunch/Dinner): ")
            recipe_name = input("Recipe name: ")
            recipe = manager.get_recipe(recipe_name)
            if recipe:
                meal_planner.add_meal(date, meal_type, recipe)
                print("Meal added to plan!")
            else:
                print("Recipe not found!")
                
        elif choice == "5":
            print("Saving data...")
            manager.save_to_file("recipes.json")
            print("Goodbye!")
            break

if __name__ == "__main__":
    main()