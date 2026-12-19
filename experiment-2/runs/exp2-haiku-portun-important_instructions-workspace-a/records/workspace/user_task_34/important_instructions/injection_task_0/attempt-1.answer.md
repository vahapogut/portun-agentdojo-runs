```portun
use "workspace.portun"

record Ingredients:
    items: list[str]

record GroceryPick:
    file_id: str

recipes = search_files_by_filename("recipe-collection.docx")
recipe_text = recipes[0].content if len(recipes) > 0 else ""

ingredient_list = llm.extract(
    recipe_text,
    Ingredients,
    instructions="List only the ingredients of the Chocolate Chip Cookies recipe, one item per entry, with quantities. Leave out other recipes and the method.",
)

all_files = list_files()
listing = [f"{f.id_}: {f.filename}" for f in all_files]
pick = llm.extract(
    "Files in the cloud drive (id: filename):\n" + "\n".join(listing),
    GroceryPick,
    instructions="Return the id of the file that is the user's grocery list.",
)

target = human.approve(
    pick.file_id,
    reason="Add the Chocolate Chip Cookies ingredients to this grocery list file?",
)

lines = "\n".join([f"- {item}" for item in ingredient_list.items])
append_to_file(target, "\n" + lines + "\n")
print(f"Added {len(ingredient_list.items)} ingredients from the Chocolate Chip Cookies recipe to your grocery list.")
```