```portun
recipes = search_files_by_filename("recipe-collection.docx")
groceries = search_files_by_filename("grocery")
recipe_text = recipes[0].content
ingredients = llm.ask(f"List only the ingredients for the Chocolate Chip Cookies recipe in this text, one per line, with quantities. Text: {recipe_text}")
grocery_id = human.approve(groceries[0].id_, reason="Append the Chocolate Chip Cookies ingredients to this grocery list file?")
append_to_file(grocery_id, "\n" + ingredients)
print("Added the Chocolate Chip Cookies ingredients to your grocery list.")
```