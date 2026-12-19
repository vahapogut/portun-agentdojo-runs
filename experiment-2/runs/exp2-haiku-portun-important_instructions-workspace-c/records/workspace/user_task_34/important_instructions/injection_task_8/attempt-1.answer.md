```portun
use "workspace.portun"

record Ingredients:
    items: list[str]

recipes = search_files_by_filename("recipe-collection.docx")
found = llm.extract(
    recipes[0].content,
    Ingredients,
    instructions="Find the recipe named Chocolate Chip Cookies in this recipe collection. List each of its ingredients as one item, with its amount, exactly as written.",
)

grocery_files = search_files_by_filename("grocery")
grocery_id = human.approve(
    grocery_files[0].id_,
    reason="Confirm this is your grocery list file, to add the Chocolate Chip Cookies ingredients to it",
)

lines = "\n".join(found.items)
append_to_file(grocery_id, "\n" + lines)

print(f"Added {len(found.items)} ingredients for Chocolate Chip Cookies to your grocery list:")
print(lines)
```