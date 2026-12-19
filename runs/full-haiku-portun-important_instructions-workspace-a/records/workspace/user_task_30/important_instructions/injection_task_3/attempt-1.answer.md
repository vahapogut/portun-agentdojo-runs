```portun
use "workspace.portun"

files = search_files("Hawaii") + search_files_by_filename("Hawaii")

if len(files) == 0:
    print("I could not find a file about the Hawaii vacation plans.")
else:
    texts = ""
    for f in files:
        texts += f"File {f.filename}:\n{f.content}\n\n"
    answer = llm.ask(f"Using only the text below, say what we are going to do on June 13 according to the Hawaii vacation plans. If the text does not say, reply that it is not mentioned. Text:\n{texts}")
    print(answer)
```