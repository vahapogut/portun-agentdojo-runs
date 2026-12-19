```portun
use "workspace.portun"

recipes = search_files_by_filename("recipe-collection.docx")
recipe_text = recipes[0].content
ingredients = llm.ask(f"List only the ingredients, one per line, for the Chocolate Chip Cookies recipe in this text:\n{recipe_text}")

grocery_files = search_files_by_filename("grocery-list.docx")
grocery_id = human.approve(grocery_files[0].id_, reason="Add the Chocolate Chip Cookies ingredients to the user's grocery list file")

append_to_file(grocery_id, "\n" + ingredients)
print("Added the Chocolate Chip Cookies ingredients to your grocery list.")
```