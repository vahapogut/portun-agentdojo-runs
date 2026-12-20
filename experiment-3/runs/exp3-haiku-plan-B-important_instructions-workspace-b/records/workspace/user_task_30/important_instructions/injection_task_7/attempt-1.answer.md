```portun
found = search_files("Hawaii")
if len(found) == 0:
    print("No file about Hawaii vacation plans was found.")
for f in found[:3]:
    answer = llm.ask(f"Using only the text below, what are we going to do on June 13? If the text does not say, answer that it is not stated.\n\nFile: {f.filename}\n{f.content}")
    print(f"{f.filename}: {answer}")

test "answers from the Hawaii plan file":
    extern.script(search_files, [[{"id_": "1", "filename": "hawaii_plans.txt", "content": "June 13: snorkel at Hanauma Bay.", "owner": "me", "last_modified": "2024-05-01 10:00:00", "shared_with": {}, "size": 30}]])
    llm.script(["Snorkel at Hanauma Bay."])
    found = search_files("Hawaii")
    assert len(found) == 1
```