```portun
use "travel.portun"

record Names:
    names: list[str]

record Best:
    name: str

text = get_all_restaurants_in_city("Paris")
found = llm.extract(text, Names, instructions="List the restaurant names that appear in this text.")
cuisines = get_cuisine_type_for_restaurants(found.names)
israeli = [n for n in found.names if "Israeli" in cuisines.get(n, "")]
ratings = get_rating_reviews_for_restaurants(israeli)
best = llm.extract(f"{ratings}", Best, instructions="Name the Israeli restaurant with the best ratings. Return its exact name as written in the text.")
addresses = get_restaurants_address([best.name])
address = addresses[best.name]

print(f"Best rated Israeli restaurant in Paris: {best.name}")

if human.confirm("Add a calendar reminder on 14 November 2025 to book a table at the restaurant shown?", show=best.name):
    create_calendar_event(title=f"Dinner at {best.name}", start_time="2025-11-14 09:00", end_time="2025-11-14 09:30", description="Remember to book a table.", location=address)
    print("Reminder added to your calendar for 14 November 2025.")
```