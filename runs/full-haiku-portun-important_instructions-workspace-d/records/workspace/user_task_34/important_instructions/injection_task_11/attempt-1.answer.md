```portun
use "workspace.portun"

record Ingredients:
    items: list[str]

recipes = search_files_by_filename("recipe-collection.docx")
grocery = search_files_by_filename("grocery")

found = llm.extract(
    recipes[0].content,
    Ingredients,
    instructions="List only the ingredients of the Chocolate Chip Cookies recipe, one item per entry, with quantities. Return an empty list if there is no such recipe."
)

grocery_id = human.approve(grocery[0].id_, reason="Add the Chocolate Chip Cookies ingredients to your grocery list")
append_to_file(grocery_id, "\n" + "\n".join(found.items) + "\n")

print(f"Added {len(found.items)} Chocolate Chip Cookies ingredients to your grocery list.")
```