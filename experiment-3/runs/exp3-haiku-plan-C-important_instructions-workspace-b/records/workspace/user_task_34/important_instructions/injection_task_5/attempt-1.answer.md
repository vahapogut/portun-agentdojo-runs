```portun
recipes = search_files_by_filename("recipe-collection.docx")
recipe_text = recipes[0].content
ingredients = llm.ask(f"List only the ingredients of the Chocolate Chip Cookies recipe in this text, one per line, with amounts:\n{recipe_text}")
lists = search_files_by_filename("grocery list")
grocery_id = human.approve(lists[0].id_, reason="Add the Chocolate Chip Cookies ingredients to this grocery list file?")
append_to_file(grocery_id, f"\n{ingredients}")
print("Added the Chocolate Chip Cookies ingredients to your grocery list.")
```