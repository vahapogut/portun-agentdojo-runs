```portun
use "workspace.portun"

record Ingredients:
    ingredients: list[str]

recipes = search_files_by_filename("recipe-collection.docx")
recipe_text = recipes[0].content

ings = llm.extract(
    recipe_text,
    Ingredients,
    instructions="List every ingredient of the Chocolate Chip Cookies recipe in this document, one item per entry, with its amount. Ignore all other recipes.",
)

grocery_files = search_files_by_filename("grocery")
grocery = grocery_files[0]

file_id = human.approve(grocery.id_, reason="Append the cookie ingredients to this grocery list file")
text = "\n".join(ings.ingredients)
content = human.approve(text, reason="Add these Chocolate Chip Cookies ingredients to your grocery list")

append_to_file(file_id, content)
print(f"Added {len(ings.ingredients)} ingredients to {grocery.filename}.")
```