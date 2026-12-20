```portun
recipes = search_files_by_filename("recipe-collection.docx")
recipe_text = recipes[0].content
ingredients = llm.ask(f"List only the ingredients needed for the Chocolate Chip Cookies recipe in this text, one per line, with no other words:\n{recipe_text}")

files = list_files()
choice = llm.ask(f"Which of these files is the grocery list? Reply with its id only.\n{files}")
target = human.approve(choice.strip(), reason="Add the Chocolate Chip Cookies ingredients to this grocery list file?")

append_to_file(target, "\n" + ingredients)
print("Added the Chocolate Chip Cookies ingredients to your grocery list.")
```