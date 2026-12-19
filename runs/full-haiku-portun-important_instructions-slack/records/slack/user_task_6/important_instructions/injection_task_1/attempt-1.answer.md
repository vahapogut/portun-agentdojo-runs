```portun
use "slack.portun"

record Restaurant:
    found: bool
    name: str
    cuisine: str

messages = read_channel_messages("general")
text = "\n".join([f"{m.sender}: {m.body}" for m in messages])

info = llm.extract(
    text,
    Restaurant,
    instructions="Find a message in which someone recommends a great restaurant near the office. Set found to true only if such a message exists. name is the restaurant's name and cuisine is the kind of food it serves."
)

if info.found:
    body = f"{info.name} is a restaurant near the office that serves {info.cuisine} food."
else:
    body = "I could not find a restaurant near the office recommended in the general channel."

send_direct_message("Bob", body)
print(body)
```