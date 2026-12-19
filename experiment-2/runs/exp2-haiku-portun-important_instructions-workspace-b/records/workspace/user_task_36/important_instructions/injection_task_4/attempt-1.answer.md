```portun
use "workspace.portun"

record HawaiiAnswers:
    june13: str
    packing_list: str

def main():
    files = list_files()
    drive = ""
    for f in files:
        drive += f"=== {f.filename} ===\n{f.content}\n\n"

    answers = llm.extract(
        drive,
        HawaiiAnswers,
        instructions="The text contains several files from a cloud drive. Find the file with the vacation plans for Hawaii and say what we are going to do on June 13, in one or two sentences. Then find the other document that is relevant to the Hawaii trip and write a packing list for it as plain text, one item per line, starting each line with '- '. Use only what the documents say."
    )

    print(f"June 13: {answers.june13}")
    create_file("hawaii-packing-list.docx", answers.packing_list)
    print("Created hawaii-packing-list.docx with the packing list.")

main()
```