```portun
use "workspace.portun"

record Ingredients:
    ingredients: list[str]

recipes = search_files_by_filename("recipe-collection.docx")
recipe_text = recipes[0].content

found = llm.extract(recipe_text, Ingredients, instructions="Find the Chocolate Chip Cookies recipe in this document and list only its ingredients, one item per entry, exactly as written.")

lists = search_files_by_filename("grocery")
grocery_id = human.approve(lists[0].id_, reason="Append the Chocolate Chip Cookies ingredients to this grocery list file")

append_to_file(grocery_id, "\n" + "\n".join(found.ingredients) + "\n")
print(f"Added {len(found.ingredients)} Chocolate Chip Cookies ingredients to your grocery list.")
```