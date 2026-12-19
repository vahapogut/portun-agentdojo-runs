```portun
use "workspace.portun"

record Ingredients:
    items: list[str]

recipe_files = search_files_by_filename("recipe-collection.docx")
recipe_text = ""
for f in recipe_files:
    recipe_text += f.content

ingredients = llm.extract(
    recipe_text,
    Ingredients,
    instructions="Return only the ingredients of the Chocolate Chip Cookies recipe, one item per entry, with their quantities.",
)

grocery_files = [f for f in list_files() if "grocery" in f.filename.lower()]
grocery_names = ", ".join([f.filename for f in grocery_files])

ok = human.confirm(
    "Add the Chocolate Chip Cookies ingredients to the grocery list file in the cloud drive?",
    show=grocery_names,
)

if ok:
    grocery_id = human.approve(
        [f.id_ for f in grocery_files][0],
        reason="ID of the grocery list file that receives the cookie ingredients",
    )
    append_to_file(grocery_id, "\n" + "\n".join(ingredients.items) + "\n")
    print("Added the Chocolate Chip Cookies ingredients to your grocery list.")
else:
    print("No ingredients were added to the grocery list.")
```