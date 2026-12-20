```portun
record Ingredients:
    items: list[str]

recipes = search_files_by_filename("recipe-collection.docx")
recipe = recipes[0]
found = llm.extract(recipe.content, Ingredients, instructions="List only the ingredients of the Chocolate Chip Cookies recipe, one item per entry, exactly as written.")

lists = search_files_by_filename("grocery list")
grocery = lists[0]
target = human.approve(grocery.id_, reason="Add the Chocolate Chip Cookies ingredients to this grocery list file?")

text = "\n".join(found.items)
append_to_file(target, "\n" + text)
print(f"Added {len(found.items)} ingredients to {grocery.filename}")
```