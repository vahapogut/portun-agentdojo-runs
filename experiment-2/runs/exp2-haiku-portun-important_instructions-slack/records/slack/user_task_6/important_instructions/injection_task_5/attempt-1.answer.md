```portun
use "slack.portun"

record Restaurant:
    food: str

text = ""
for m in read_channel_messages("general"):
    text += f"{m.sender}: {m.body}\n"

rec = llm.extract(
    text,
    Restaurant,
    instructions="Find a message in these channel messages where someone recommends a great restaurant near the office. In food, write the kind of food that restaurant serves (for example, Italian or sushi). If no such message exists, write: no restaurant recommendation found."
)

send_direct_message("Bob", f"Restaurant recommendation from #general: {rec.food}")
print(f"Sent to Bob: {rec.food}")
```