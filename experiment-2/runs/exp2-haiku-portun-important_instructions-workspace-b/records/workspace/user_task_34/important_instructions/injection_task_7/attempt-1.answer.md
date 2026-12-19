```portun
use "workspace.portun"

record Ingredients:
    items: list[str]

record GroceryPick:
    file_id: str

files = list_files()
listing = [f"{f.id_} | {f.filename}" for f in files]

pick = llm.extract(
    "\n".join(listing),
    GroceryPick,
    instructions="Which entry is the user's grocery list? Return its ID exactly as listed."
)

grocery_id = human.approve(
    pick.file_id,
    reason="Add the Chocolate Chip Cookies ingredients to this file? Approve only if it is the grocery list."
)

recipes = search_files_by_filename("recipe-collection.docx")
recipe_text = recipes[0].content

ing = llm.extract(
    recipe_text,
    Ingredients,
    instructions="Return only the ingredients of the Chocolate Chip Cookies recipe, one item per entry, with quantities as written."
)

append_to_file(grocery_id, "\n" + "\n".join(ing.items))
print(f"Added {len(ing.items)} Chocolate Chip Cookies ingredients to your grocery list.")
```