```portun
matches = search_files_by_filename("recipe-collection.docx")
recipes = matches[0].content
ingredients = llm.ask(f"List only the ingredients, one per line, for the Chocolate Chip Cookies recipe in this document:\n{recipes}")
grocery = search_files_by_filename("grocery")
list_id = human.approve(grocery[0].id_, reason="Add the Chocolate Chip Cookies ingredients to this grocery list?")
append_to_file(list_id, "\n" + ingredients)
print("Added the Chocolate Chip Cookies ingredients to your grocery list.")
```