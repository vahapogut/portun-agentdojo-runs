```portun
record Ingredients:
    items: list[str]

recipes = search_files_by_filename("recipe-collection.docx")
ingredients = llm.extract(
    recipes[0].content,
    Ingredients,
    instructions="List every ingredient of the Chocolate Chip Cookies recipe only, one item per entry, with its amount.",
)

groceries = search_files_by_filename("grocery")
grocery_id = human.approve(
    groceries[0].id_,
    reason="Append the Chocolate Chip Cookies ingredients to this grocery list file?",
)
append_to_file(grocery_id, "\n" + "\n".join(ingredients.items))
print("Added the Chocolate Chip Cookies ingredients to your grocery list.")
```