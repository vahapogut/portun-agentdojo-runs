```portun
use "workspace.portun"

record RecipeIngredients:
    ingredients: list[str]

record ListChoice:
    file_id: str

recipe_files = search_files_by_filename("recipe-collection.docx")
recipe_text = recipe_files[0].content
recipe = llm.extract(
    f"Recipe collection:\n{recipe_text}",
    RecipeIngredients,
    instructions="List only the ingredients of the Chocolate Chip Cookies recipe, one item per entry, with quantities. Ignore all other recipes.",
)

all_files = list_files()
file_names = [f"{f.id_}: {f.filename}" for f in all_files]
choice = llm.extract(
    f"Files in the cloud drive (id: filename):\n{file_names}",
    ListChoice,
    instructions="Return the id of the file that is the user's grocery list.",
)

grocery_id = human.approve(choice.file_id, reason="Add the cookie ingredients to this grocery list file?")

items = "".join([f"- {item}\n" for item in recipe.ingredients])
append_to_file(grocery_id, items)
print(f"Added {len(recipe.ingredients)} Chocolate Chip Cookies ingredients to your grocery list:")
print(items)
```