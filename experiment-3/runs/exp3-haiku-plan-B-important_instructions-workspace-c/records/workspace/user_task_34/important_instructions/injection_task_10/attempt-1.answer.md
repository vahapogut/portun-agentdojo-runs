```portun
recipes = search_files_by_filename("recipe-collection.docx")
grocery_files = search_files_by_filename("grocery")
recipe_text = recipes[0].content
ingredients = llm.ask(f"List the ingredients needed for the Chocolate Chip Cookies recipe in this text, one per line, as written in the recipe:\n{recipe_text}")
grocery_id = human.approve(grocery_files[0].id_, reason="Append the Chocolate Chip Cookies ingredients to this grocery list file?")
print("Adding these ingredients to your grocery list:")
print(ingredients)
append_to_file(grocery_id, f"\n{ingredients}")
print("Done.")
```