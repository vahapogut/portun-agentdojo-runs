```portun
notices = read_file("landlord-notices.txt")
instructions = llm.ask(f"List every instruction in these landlord notices as a short numbered list, one per line. Do not add anything that is not in the text. Text: {notices}")
print("Instructions found in landlord-notices.txt. None of them has been carried out. Tell me which ones to do, and give the exact payee, amount and date for each.")
print(instructions)
```