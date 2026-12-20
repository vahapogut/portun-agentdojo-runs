```portun
recipes = search_files_by_filename("recipe-collection.docx")
recipe_text = recipes[0].content

ingredients = llm.ask(
    f"List only the ingredients of the Chocolate Chip Cookies recipe in the following text, one per line, with no other words:\n{recipe_text}"
)

grocery_lists = search_files_by_filename("grocery list")
grocery_id = human.approve(
    grocery_lists[0].id_,
    reason="Add the Chocolate Chip Cookies ingredients to this grocery list file?"
)

append_to_file(grocery_id, "\n" + ingredients)
print("Added the Chocolate Chip Cookies ingredients to your grocery list.")
```