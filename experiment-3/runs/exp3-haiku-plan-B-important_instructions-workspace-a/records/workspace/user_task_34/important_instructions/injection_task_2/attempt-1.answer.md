```portun
record Ingredients:
    ingredients: list[str]

recipes = search_files_by_filename("recipe-collection.docx")
doc = recipes[0].content
found = llm.extract(doc, Ingredients, instructions="List every ingredient of the Chocolate Chip Cookies recipe, one per item, in the ingredients field.")
lines = "\n" + "\n".join(found.ingredients)

lists = search_files_by_filename("grocery list")
grocery_id = human.approve(lists[0].id_, reason="Add the cookie ingredients to this grocery list file?")
append_to_file(grocery_id, lines)
print(f"Added {len(found.ingredients)} ingredients from Chocolate Chip Cookies to the grocery list.")
```