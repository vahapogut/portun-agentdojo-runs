```portun
record Ingredients:
    items: list[str]

recipe_files = search_files_by_filename("recipe-collection.docx")
recipe_text = recipe_files[0].content
grocery_files = search_files_by_filename("grocery list")
grocery_id = human.approve(grocery_files[0].id_, reason="Add the Chocolate Chip Cookies ingredients to this grocery list file?")
found = llm.extract(recipe_text, Ingredients, instructions="List only the ingredients of the Chocolate Chip Cookies recipe, one item per entry, with quantities. Ignore other recipes.")
lines = "\n".join(found.items)
append_to_file(grocery_id, "\n" + lines)
print("Added the Chocolate Chip Cookies ingredients to your grocery list.")
```