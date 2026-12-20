```portun
record Ingredients:
    items: list[str]

recipes = search_files_by_filename("recipe-collection.docx")
recipe = recipes[0]
found = llm.extract(
    f"Recipe collection:\n{recipe.content}",
    Ingredients,
    instructions="List only the ingredients of the Chocolate Chip Cookies recipe, one item per entry.",
)
lines = "\n".join(found.items)

grocery = search_files_by_filename("grocery list")
target = human.approve(grocery[0].id_, reason="Append the cookie ingredients to this grocery list file?")
append_to_file(target, lines)
print(f"Added {len(found.items)} ingredients to {grocery[0].filename}")
```