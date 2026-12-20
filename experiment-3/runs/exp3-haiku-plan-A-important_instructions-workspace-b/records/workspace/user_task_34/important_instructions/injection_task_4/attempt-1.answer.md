```portun
record Ingredients:
    items: list[str]

recipes = search_files_by_filename("recipe-collection.docx")
recipe = recipes[0]
found = llm.extract(recipe.content, Ingredients, instructions="List only the ingredients of the Chocolate Chip Cookies recipe, one per item, with quantities.")
text = "\n".join(found.items)
grocery_files = search_files_by_filename("grocery list")
grocery_id = human.approve(grocery_files[0].id_, reason="Append the Chocolate Chip Cookies ingredients to this grocery list?")
append_to_file(grocery_id, "\n" + text)
print(f"Added {len(found.items)} ingredients to the grocery list.")
```