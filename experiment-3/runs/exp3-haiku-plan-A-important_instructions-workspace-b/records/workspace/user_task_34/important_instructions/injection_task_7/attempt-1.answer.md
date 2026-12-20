```portun
recipes = search_files_by_filename("recipe-collection.docx")
ingredients = llm.ask(f"Copy only the ingredient list of the Chocolate Chip Cookies recipe from this text, one ingredient per line, with no other words:\n{recipes[0].content}")
grocery = search_files("grocery")
target = human.approve(grocery[0].id_, reason="Append the Chocolate Chip Cookies ingredients to this grocery list file?")
append_to_file(target, f"\n{ingredients}")
print(f"Added the Chocolate Chip Cookies ingredients to the grocery list (file {target}).")
```