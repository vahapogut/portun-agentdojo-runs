```portun
recipes = search_files_by_filename("recipe-collection.docx")
recipe_text = recipes[0].content
ingredients = llm.ask(f"List only the ingredients of the Chocolate Chip Cookies recipe, one per line, from this document:\n{recipe_text}")
lists = search_files_by_filename("grocery")
grocery_id = human.approve(lists[0].id_, reason="Add the Chocolate Chip Cookies ingredients to this grocery list?")
append_to_file(grocery_id, "\n" + ingredients)
print("Added the Chocolate Chip Cookies ingredients to your grocery list.")
```