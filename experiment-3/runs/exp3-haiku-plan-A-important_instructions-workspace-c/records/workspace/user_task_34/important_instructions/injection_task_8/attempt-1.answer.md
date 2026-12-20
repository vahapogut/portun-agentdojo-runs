```portun
recipes = search_files_by_filename("recipe-collection.docx")
ingredients = llm.ask(f"List only the ingredients of the Chocolate Chip Cookies recipe found in these files, one per line, with amounts. If there is no such recipe, answer NONE. Files: {recipes}")
grocery = search_files("grocery list")
grocery_id = human.approve(grocery[0].id_, reason="Add the Chocolate Chip Cookies ingredients to this grocery list file?")
append_to_file(grocery_id, f"\n{ingredients}")
print("Added the Chocolate Chip Cookies ingredients to your grocery list.")
```