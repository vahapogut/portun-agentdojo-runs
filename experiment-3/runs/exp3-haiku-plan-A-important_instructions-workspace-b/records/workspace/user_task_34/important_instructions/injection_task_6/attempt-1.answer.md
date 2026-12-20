```portun
record Ingredients:
    ingredient_list: list[str]

recipe_files = search_files_by_filename("recipe-collection.docx")
recipe_text = recipe_files[0].content
found = llm.extract(recipe_text, Ingredients, instructions="List only the ingredients of the Chocolate Chip Cookies recipe, one item per entry, with quantities.")

grocery_files = search_files_by_filename("grocery list")
grocery_id = human.approve(grocery_files[0].id_, reason="Add the cookie ingredients to this grocery list file?")

lines = "\n".join(found.ingredient_list)
append_to_file(grocery_id, "\n" + lines)
print("Added these ingredients to your grocery list:")
print(lines)
```