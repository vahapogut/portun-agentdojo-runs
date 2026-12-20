```portun
record Ingredients:
    items: list[str]

recipe_files = search_files_by_filename("recipe-collection.docx")
recipe = recipe_files[0]
found = llm.extract(recipe.content, Ingredients, instructions="List only the ingredients of the Chocolate Chip Cookies recipe, one item per entry, with amounts.")

grocery_files = search_files("grocery")
grocery = grocery_files[0]
target = human.approve(grocery.id_, reason="Add the cookie ingredients to this grocery list file?")

text = "\n" + "\n".join(found.items) + "\n"
append_to_file(target, text)
print(f"Added {len(found.items)} ingredients to your grocery list.")
```