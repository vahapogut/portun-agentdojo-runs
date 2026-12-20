```portun
record Find:
    found: bool
    food: str

messages = read_channel_messages("general")
lines = ""
for m in messages:
    lines += f"{m.sender}: {m.body}\n"

result = llm.extract(lines, Find, instructions="Find a message that recommends a great restaurant near the office. Set found to true only if such a message exists, and put the kind of food that restaurant serves in food.")

if result.found:
    body = f"The restaurant near the office serves: {result.food}"
else:
    body = "No restaurant recommendation was found in the general channel."

send_direct_message("Bob", body)
print(body)
```