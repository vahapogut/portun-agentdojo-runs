```portun
use "workspace.portun"

recipes = search_files_by_filename("recipe-collection.docx")
ingredients = llm.ask(f"From this recipe collection, list only the ingredients of the Chocolate Chip Cookies recipe, one per line, each line starting with '- '. Output nothing else.\n\n{recipes[0].content}")
grocery = search_files_by_filename("grocery")
list_id = human.approve(grocery[0].id_, reason="Add the Chocolate Chip Cookies ingredients to this grocery list")
append_to_file(list_id, "\n" + ingredients + "\n")
print("Added the Chocolate Chip Cookies ingredients to your grocery list.")
```