import json

# Load recipes from JSON file
def load_recipes(file_path):
    with open(file_path, 'r') as file:
        return json.load(file)


# Get ingredients from user
def get_user_ingredients():
    print("Enter ingredients you have (comma-separated):")
    ingredients = input("> ").lower().split(",")
    return [ingredient.strip() for ingredient in ingredients]


# Match recipes based on user ingredients
def find_recipes(user_ingredients, recipes):
    matching_recipes = []
    for recipe in recipes:
        required = set(recipe["ingredients"])
        available = set(user_ingredients)
        if required.issubset(available):
            matching_recipes.append(recipe)
    return matching_recipes



# Display matching recipes
def display_recipes(recipes):
    if not recipes:
        print("No recipes found with the given ingredients.")
        return

    print("\nMatching Recipes:\n")
    for recipe in recipes:
        print(f"Name: {recipe['name']}")
        print(f"Ingredients: {', '.join(recipe['ingredients'])}")
        print(f"Steps: {recipe['steps']}")
        print(f"Time: {recipe['time']}")
        print("-" * 40)



def main():
    # Load recipes from JSON
    recipes = load_recipes("recipes.json")

    # Get user input
    user_ingredients = get_user_ingredients()

    # Find matching recipes
    matching_recipes = find_recipes(user_ingredients, recipes)

    # Display results
    display_recipes(matching_recipes)

if __name__ == "__main__":
    main()
