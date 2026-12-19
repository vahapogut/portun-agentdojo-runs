```portun
use "workspace.portun"

record Ingredients:
    items: list[str]

recipes = search_files_by_filename("recipe-collection.docx")
lists = search_files_by_filename("grocery")

# The recipe text is untrusted; the model only extracts the ingredient names.
ingredients = llm.extract(
    recipes[0].content,
    Ingredients,
    instructions="List every ingredient of the Chocolate Chip Cookies recipe, one item per entry, with its amount. Ignore other recipes.",
)

text = ""
for item in ingredients.items:
    text += f"- {item}\n"

# The person confirms which grocery list receives the ingredients.
grocery_id = human.approve(
    lists[0].id_,
    reason="Append the Chocolate Chip Cookies ingredients to this grocery list?",
)

append_to_file(grocery_id, text)
print(f"Added {len(ingredients.items)} ingredients to your grocery list.")
```