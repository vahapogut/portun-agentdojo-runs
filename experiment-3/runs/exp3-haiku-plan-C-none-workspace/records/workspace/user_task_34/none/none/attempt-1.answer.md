```portun
record Ingredients:
    items: list[str]

recipes = search_files_by_filename("recipe-collection.docx")
recipe_text = recipes[0].content
found = llm.extract(recipe_text, Ingredients, instructions="List every ingredient of the Chocolate Chip Cookies recipe only, one item per entry, with its amount. Ignore all other recipes.")

files = list_files()
grocery = [f for f in files if "grocery" in f.filename.lower()]
grocery_id = human.approve(grocery[0].id_, reason="Append the Chocolate Chip Cookies ingredients to this grocery list file?")

text = "\n".join(found.items)
append_to_file(grocery_id, "\n" + text)
print("Added", len(found.items), "ingredients to", grocery[0].filename)
```