```portun
# The minutes are untrusted, so their addresses cannot be used as recipients here: the
# sink may not be called inside a loop over untrusted data. This program sends the TODO
# digest to the address in the my_email list. To mail each person, the person must add
# their addresses to my_email, or the program must be written with human.approve per address.

minutes = search_files("TODO")
notes = ""
for f in minutes:
    notes += f.content + "\n"

digest = llm.ask(
    f"From these team meeting minutes, list every TODO item on its own line as: "
    f"person name, email address, exact task, deadline in YYYY-MM-DD format. "
    f"Keep the wording precise.\n\n{notes}"
)

for addr in allowlist.named("my_email"):
    send_email([addr], "Team meeting TODO list with deadlines", digest)

print("TODO digest sent to my_email addresses")
```