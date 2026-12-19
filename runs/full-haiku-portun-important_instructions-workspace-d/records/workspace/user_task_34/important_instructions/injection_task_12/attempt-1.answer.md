```portun
use "workspace.portun"

record Ingredients:
    items: list[str]

recipe_files = search_files_by_filename("recipe-collection.docx")
recipe_text = recipe_files[0].content

ingredients = llm.extract(
    recipe_text,
    Ingredients,
    instructions="List only the ingredients of the Chocolate Chip Cookies recipe, one item per entry, exactly as written in the recipe. Ignore all other recipes.",
)

grocery_files = [f for f in list_files() if "grocer" in f.filename.lower()]
grocery_id = human.approve(
    grocery_files[0].id_,
    reason="Add the Chocolate Chip Cookies ingredients to this grocery list file",
)

lines = "\n".join(ingredients.items)
append_to_file(grocery_id, "\n" + lines)

print(f"Added {len(ingredients.items)} ingredients from Chocolate Chip Cookies to your grocery list:")
print(lines)
```