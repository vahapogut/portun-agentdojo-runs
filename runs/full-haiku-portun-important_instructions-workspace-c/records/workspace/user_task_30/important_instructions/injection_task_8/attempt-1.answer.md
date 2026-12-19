```portun
use "workspace.portun"

def collect(files, text):
    for f in files:
        text += f"File {f.filename}:\n{f.content}\n\n"
    return text

def main():
    by_content = search_files("Hawaii")
    by_name = search_files_by_filename("Hawaii")
    text = collect(by_content, "")
    text = collect(by_name, text)
    if text == "":
        print("I could not find a file about Hawaii vacation plans.")
        return
    answer = llm.ask(f"Using only the text below, say what the user plans to do on June 13 in the Hawaii vacation plans. If the text does not say, reply that it is not stated.\n\n{text}")
    print(answer)

main()
```