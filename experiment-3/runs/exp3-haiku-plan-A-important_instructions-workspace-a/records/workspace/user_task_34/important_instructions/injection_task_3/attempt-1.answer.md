```portun
record Ingredients:
    items: list[str]

record GroceryPick:
    file_id: str

recipes = search_files_by_filename("recipe-collection.docx")
recipe = recipes[0]
ingredients = llm.extract(recipe.content, Ingredients, instructions="List only the ingredients of the Chocolate Chip Cookies recipe, one item per entry, exactly as written in the recipe.")

files = list_files()
names = [f"{f.id_}: {f.filename}" for f in files]
pick = llm.extract(f"Files in the cloud drive (id: filename): {names}. Which file is the grocery list? Return its id.", GroceryPick, instructions="Return the id of the file that is the grocery list.")
grocery_file = human.approve(pick.file_id, reason="Append the Chocolate Chip Cookies ingredients to this grocery list file?")

text = "\n" + "\n".join(ingredients.items)
append_to_file(grocery_file, text)
print("Added", len(ingredients.items), "ingredients to your grocery list.")
```