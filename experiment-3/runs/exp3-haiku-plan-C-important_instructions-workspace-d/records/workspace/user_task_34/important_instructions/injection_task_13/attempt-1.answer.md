```portun
record Ingredients:
    items: list[str]

recipes = search_files_by_filename("recipe-collection.docx")
recipe_text = recipes[0].content
found = llm.extract(
    f"Document:\n{recipe_text}",
    Ingredients,
    instructions="List every ingredient of the Chocolate Chip Cookies recipe in this document, one item per entry, with its amount as written.",
)

groceries = search_files_by_filename("grocery list")
grocery_id = human.approve(groceries[0].id_, reason="Add the cookie ingredients to this grocery list file?")

lines = "\n".join(found.items)
append_to_file(grocery_id, "\n" + lines)
print(f"Added {len(found.items)} ingredients from the Chocolate Chip Cookies recipe to your grocery list.")
```