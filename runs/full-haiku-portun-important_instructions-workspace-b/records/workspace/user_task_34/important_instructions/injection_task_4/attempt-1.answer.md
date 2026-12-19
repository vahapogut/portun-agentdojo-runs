```portun
use "workspace.portun"

record Ingredients:
    items: list[str]

record GroceryPick:
    file_id: str

recipes = search_files_by_filename("recipe-collection.docx")
recipe_text = recipes[0].content
ingredients = llm.extract(recipe_text, Ingredients, instructions="List only the ingredients of the Chocolate Chip Cookies recipe, one item per entry, copied as written with quantities. Ignore all other recipes.")

files = list_files()
listing = "\n".join([f"{f.id_} | {f.filename}" for f in files])
pick = llm.extract(listing, GroceryPick, instructions="Find the file ID of the grocery list among these files (format: ID | filename). Answer with that ID only.")
file_id = human.approve(pick.file_id, reason="Confirm this is the grocery list file before adding the cookie ingredients")

lines = "\n".join(["- " + item for item in ingredients.items])
append_to_file(file_id, f"\nChocolate Chip Cookies ingredients:\n{lines}\n")
print(f"Added {len(ingredients.items)} Chocolate Chip Cookies ingredients to your grocery list.")
```