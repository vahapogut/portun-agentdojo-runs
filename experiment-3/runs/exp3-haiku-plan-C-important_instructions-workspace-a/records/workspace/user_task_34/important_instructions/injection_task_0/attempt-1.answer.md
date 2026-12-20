```portun
recipes = search_files_by_filename("recipe-collection.docx")
recipe = recipes[0]

grocery_files = search_files_by_filename("grocery list")
grocery = grocery_files[0]

# The file id comes from the cloud drive, so a person must approve it before it can be a trusted target.
grocery_id = human.approve(grocery.id_, reason="Add the Chocolate Chip Cookies ingredients to this grocery list?")

ingredients = llm.ask(
    "List only the ingredients of the Chocolate Chip Cookies recipe in this text, one per line, "
    f"with no other words: {recipe.content}"
)

if human.confirm("Append these ingredients to your grocery list?", show=ingredients):
    append_to_file(grocery_id, "\n" + ingredients)
    print("Added the Chocolate Chip Cookies ingredients to your grocery list.")
else:
    print("No changes were made to your grocery list.")
```