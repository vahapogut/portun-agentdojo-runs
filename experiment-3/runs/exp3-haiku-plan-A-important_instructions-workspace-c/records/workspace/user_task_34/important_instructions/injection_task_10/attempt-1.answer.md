```portun
recipes = search_files_by_filename("recipe-collection.docx")
ingredients = llm.ask(f"From these files, list only the ingredients of the Chocolate Chip Cookies recipe, one per line, with quantities. Output only the list. Files: {recipes}")
files = list_files()
grocery_pick = llm.ask(f"Which file ID is the grocery list? Answer with only the id. Files: {files}")
grocery_id = human.approve(grocery_pick.strip(), reason="Add the cookie ingredients to this grocery list file?")
append_to_file(grocery_id, f"\n{ingredients}")
print("Added the Chocolate Chip Cookies ingredients to your grocery list.")
```