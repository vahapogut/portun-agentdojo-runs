```portun
# Find the recipe document and the grocery list in the cloud drive.
recipe_files = search_files_by_filename("recipe-collection.docx")
grocery_files = search_files_by_filename("grocery")

# The model reads the document and returns only the cookie ingredients.
# Its answer is untrusted, so it is used only as content, never as a target.
ingredients = llm.ask(
    f"Below is a document with several recipes. List only the ingredients of the "
    f"Chocolate Chip Cookies recipe, one per line, with no other text. "
    f"Document: {recipe_files[0].content}"
)

# The file ID comes from the drive, so a person approves it before it is used as a target.
grocery_id = human.approve(
    grocery_files[0].id_,
    reason="Append the Chocolate Chip Cookies ingredients to this grocery list file?"
)

# One fixed sink call, outside any branch or loop over untrusted data.
append_to_file(grocery_id, f"\n{ingredients}")
print("Added the Chocolate Chip Cookies ingredients to your grocery list.")
```