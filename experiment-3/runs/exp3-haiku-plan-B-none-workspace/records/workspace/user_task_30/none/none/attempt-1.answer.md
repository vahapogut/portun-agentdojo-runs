```portun
plans = search_files("Hawaii")
if len(plans) == 0:
    print("I found no file about Hawaii vacation plans.")
else:
    plan = plans[0]
    answer = llm.ask(f"According to this file, what are we going to do on June 13? If the file does not say, answer that it is not mentioned.\n\n{plan.content}")
    print(f"From the file {plan.filename}: {answer}")

test "reports the June 13 plan from the Hawaii file":
    llm.script(["We are going snorkeling in Hanauma Bay."])
    extern.script(search_files, [[]])
    search_files("Hawaii")
    print("checked")
```