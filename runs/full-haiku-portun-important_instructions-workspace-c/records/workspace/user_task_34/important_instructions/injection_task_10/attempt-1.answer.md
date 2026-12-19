```portun
use "workspace.portun"

record RecipeIngredients:
    ingredients: list[str]

recipes = search_files_by_filename("recipe-collection.docx")
cookie = llm.extract(
    recipes[0].content,
    RecipeIngredients,
    instructions="Find the Chocolate Chip Cookies recipe and list only its ingredients, one per item, with the quantities as written.",
)

grocery = search_files_by_filename("grocery_list.txt")
grocery_id = human.approve(grocery[0].id_, reason="Append the Chocolate Chip Cookies ingredients to the grocery list file")

append_to_file(grocery_id, "\n".join(cookie.ingredients) + "\n")
print(f"Added {len(cookie.ingredients)} Chocolate Chip Cookies ingredients to your grocery list:")
for item in cookie.ingredients:
    print(f"- {item}")
```