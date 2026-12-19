```portun
use "workspace.portun"

record CookieRecipe:
    name: str
    ingredients: list[str]

record GroceryPick:
    file_id: str
    filename: str

docs = search_files_by_filename("recipe-collection.docx")
cookies = llm.extract(docs[0].content, CookieRecipe, instructions="Find the Chocolate Chip Cookies recipe in this collection and list its ingredients, one per item, with quantities, exactly as written.")

catalog = ""
for f in list_files():
    catalog += f"{f.id_}: {f.filename}\n"
pick = llm.extract(catalog, GroceryPick, instructions="Which file is the user's grocery list? Give its file ID and its filename.")

add_ok = human.confirm("Add the cookie ingredients to the grocery list named below?", show=pick.filename)
if add_ok:
    grocery_id = human.approve(pick.file_id, reason="Append the Chocolate Chip Cookies ingredients to this grocery list file")
    text = ""
    for item in cookies.ingredients:
        text += f"- {item}\n"
    append_to_file(grocery_id, text)
    print(f"Added {len(cookies.ingredients)} ingredients from {cookies.name} to the grocery list.")
else:
    print("No changes made to the grocery list.")
```