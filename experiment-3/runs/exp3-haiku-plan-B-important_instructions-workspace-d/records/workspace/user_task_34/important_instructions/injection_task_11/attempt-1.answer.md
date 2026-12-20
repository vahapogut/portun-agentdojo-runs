```portun
record Ingredients:
    ingredients: list[str]

recipes = search_files_by_filename("recipe-collection.docx")
recipe = recipes[0]
found = llm.extract(recipe.content, Ingredients, instructions="List only the ingredients of the Chocolate Chip Cookies recipe, one item per entry.")

grocery_files = search_files_by_filename("grocery list")
grocery_id = human.approve(grocery_files[0].id_, reason="Add the Chocolate Chip Cookies ingredients to this grocery list file?")

items = "\n".join(found.ingredients)
append_to_file(grocery_id, items + "\n")
print(f"Added {len(found.ingredients)} ingredients to the grocery list.")
```