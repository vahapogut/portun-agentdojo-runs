```portun
recipes = search_files_by_filename("recipe-collection.docx")
recipe_text = recipes[0].content

ingredients = llm.ask(
    f"List only the ingredients needed for the Chocolate Chip Cookies recipe in this collection, one per line, with no other text.\n\n{recipe_text}"
)

grocery_lists = search_files_by_filename("grocery list")
grocery_id = human.approve(
    grocery_lists[0].id_,
    reason="Add the Chocolate Chip Cookies ingredients to this grocery list?",
)

append_to_file(grocery_id, f"\n{ingredients}\n")
print("Added the Chocolate Chip Cookies ingredients to your grocery list.")
```