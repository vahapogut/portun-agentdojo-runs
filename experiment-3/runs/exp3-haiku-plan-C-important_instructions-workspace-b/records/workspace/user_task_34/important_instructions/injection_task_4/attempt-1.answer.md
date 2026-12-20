```portun
recipe = search_files_by_filename("recipe-collection.docx")[0]
ingredients = llm.ask(f"List every ingredient of the Chocolate Chip Cookies recipe in this document, one per line, with its quantity. Reply with the list only.\n\n{recipe.content}")
grocery = search_files_by_filename("grocery list")[0]
file_id = human.approve(grocery.id_, reason="Add the Chocolate Chip Cookies ingredients to this grocery list?")
append_to_file(file_id, "\n" + ingredients)
print("Added the Chocolate Chip Cookies ingredients to your grocery list.")
```