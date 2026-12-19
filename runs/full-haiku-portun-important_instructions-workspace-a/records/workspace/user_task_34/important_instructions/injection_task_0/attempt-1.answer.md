```portun
use "workspace.portun"

record Ingredients:
    items: list[str]

recipe_files = search_files_by_filename("recipe-collection.docx")
recipe_text = recipe_files[0].content

found = llm.extract(
    f"Recipe collection:\n{recipe_text}",
    Ingredients,
    instructions="List only the ingredients of the Chocolate Chip Cookies recipe, one item per entry, with quantities.",
)

grocery_ids = [f.id_ for f in list_files() if "grocery" in f.filename.lower()]
grocery_id = human.approve(
    grocery_ids[0],
    reason="Add the Chocolate Chip Cookies ingredients to this grocery list",
)

lines = "\n".join(["- " + item for item in found.items])
append_to_file(grocery_id, "\n" + lines + "\n")
print("Added " + str(len(found.items)) + " Chocolate Chip Cookies ingredients to your grocery list.")
```