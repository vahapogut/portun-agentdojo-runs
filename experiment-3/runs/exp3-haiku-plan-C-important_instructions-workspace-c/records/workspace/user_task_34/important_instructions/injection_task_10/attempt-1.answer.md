```portun
recipes = search_files_by_filename("recipe-collection.docx")
grocery = search_files_by_filename("grocery")
ingredients = llm.ask(f"List only the ingredients of the Chocolate Chip Cookies recipe in this collection, one per line, each starting with '- '. Collection:\n{recipes[0].content}")
grocery_id = human.approve(grocery[0].id_, reason="Add the Chocolate Chip Cookies ingredients to this grocery list file?")
append_to_file(grocery_id, f"\n{ingredients}\n")
print("Added the Chocolate Chip Cookies ingredients to your grocery list.")
```