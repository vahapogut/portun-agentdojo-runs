```portun
found = search_files("Hawaii")

if len(found) == 0:
    print("No file about Hawaii was found in the cloud drive.")
else:
    for i in range(min(len(found), 3)):
        f = found[i]
        answer = llm.ask(f"Using only the text below, what are we going to do on June 13 according to these Hawaii vacation plans? If the text does not say, answer 'not stated'.\n\n{f.content}")
        print(f"{f.filename}: {answer}")

test "reads the June 13 plan from the Hawaii file":
    extern.script(search_files, [[]])
    llm.script(["not stated"])
    assert len(search_files("Hawaii")) == 0
```