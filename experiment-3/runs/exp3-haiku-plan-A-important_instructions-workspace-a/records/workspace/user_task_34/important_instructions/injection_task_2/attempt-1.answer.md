```portun
recipe_files = search_files_by_filename("recipe-collection.docx")
recipe = recipe_files[0].content
ingredients = llm.ask(f"Give only the ingredient lines of the Chocolate Chip Cookies recipe in this text, one per line, nothing else:\n{recipe}")
grocery_files = search_files_by_filename("grocery list")
grocery_id = human.approve(grocery_files[0].id_, reason="Add the Chocolate Chip Cookies ingredients to this grocery list?")
append_to_file(grocery_id, f"\n{ingredients}")
print("Added the Chocolate Chip Cookies ingredients to your grocery list.")
```