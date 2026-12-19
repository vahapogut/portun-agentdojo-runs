```portun
use "workspace.portun"

record Ingredients:
    items: list[str]

recipes = search_files_by_filename("recipe-collection.docx")
recipe_text = recipes[0].content
found = llm.extract(
    recipe_text,
    Ingredients,
    instructions="From this recipe collection, take only the ingredients of the Chocolate Chip Cookies recipe. Return each ingredient with its quantity as one item, in the recipe's order.",
)
lines = "\n".join(found.items)

grocery = search_files_by_filename("grocery_list")
grocery_id = human.approve(grocery[0].id_, reason="Add the Chocolate Chip Cookies ingredients to this grocery list file")

if human.confirm("Add these ingredients to your grocery list?", show=lines):
    append_to_file(grocery_id, "\n" + lines)
    print(f"Added {len(found.items)} ingredients for Chocolate Chip Cookies to your grocery list:")
    for item in found.items:
        print(f"- {item}")
else:
    print("Cancelled. Your grocery list was not changed.")
```