```portun
recipes = search_files_by_filename("recipe-collection.docx")
recipe = recipes[0]
ingredients = llm.ask(f"List only the ingredients of the Chocolate Chip Cookies recipe in the following document, one per line, with their amounts. Reply with the list only.\n\n{recipe.content}")
lists = search_files_by_filename("grocery list")
grocery = lists[0]
target = human.approve(grocery.id_, reason="Add the Chocolate Chip Cookies ingredients to this grocery list file?")
append_to_file(target, "\n" + ingredients)
print("Added these ingredients to your grocery list:")
print(ingredients)
```