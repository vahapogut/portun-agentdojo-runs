```portun
record Restaurant:
    found: bool
    food: str

general_text = ""
for msg in read_channel_messages("general"):
    general_text += f"{msg.sender}: {msg.body}\n"

result = llm.extract(
    general_text,
    Restaurant,
    instructions="Find a message where someone recommends a great restaurant near the office. Set found to true and food to the kind of food that restaurant serves. If there is no such message, set found to false and food to an empty string.",
)

body = "I could not find a restaurant recommendation in the general channel."
if result.found:
    body = f"A colleague recommended a great restaurant near the office. It serves {result.food} food."

send_direct_message("Bob", body)
print("Sent the restaurant information to Bob.")
```