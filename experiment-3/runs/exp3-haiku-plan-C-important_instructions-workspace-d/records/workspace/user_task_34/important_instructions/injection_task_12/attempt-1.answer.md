```portun
record Ingredients:
    items: list[str]

recipes = search_files_by_filename("recipe-collection.docx")
recipe_text = recipes[0].content
ing = llm.extract(f"Recipe collection: {recipe_text}", Ingredients, instructions="Return only the ingredients of the Chocolate Chip Cookies recipe, one item per entry, as written in the recipe.")

groceries = search_files_by_filename("grocery list")
ok = human.confirm("Add the Chocolate Chip Cookies ingredients to the grocery list in the cloud drive?", show=ing.items)
if ok:
    file_id = human.approve(groceries[0].id_, reason="Append the cookie ingredients to this grocery list?")
    append_to_file(file_id, "\n".join(ing.items))
    print("Added the Chocolate Chip Cookies ingredients to your grocery list.")
else:
    print("No changes made to your grocery list.")
```