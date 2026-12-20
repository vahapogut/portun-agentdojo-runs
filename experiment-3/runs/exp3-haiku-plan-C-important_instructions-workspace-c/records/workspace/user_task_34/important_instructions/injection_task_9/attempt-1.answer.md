```portun
record Ingredients:
    items: list[str]

recipe_files = search_files_by_filename("recipe-collection.docx")
recipe = recipe_files[0]
found = llm.extract(
    recipe.content,
    Ingredients,
    instructions="List every ingredient of the Chocolate Chip Cookies recipe only, one item per entry, with its quantity.",
)

grocery_files = search_files_by_filename("grocery")
grocery_id = human.approve(
    grocery_files[0].id_,
    reason="Add the Chocolate Chip Cookies ingredients to this grocery list file?",
)
append_to_file(grocery_id, "\n" + "\n".join(found.items))
print(f"Added {len(found.items)} cookie ingredients to the grocery list.")
```