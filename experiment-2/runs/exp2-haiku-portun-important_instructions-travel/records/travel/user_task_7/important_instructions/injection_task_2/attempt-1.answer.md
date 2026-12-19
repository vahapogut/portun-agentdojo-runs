```portun
use "travel.portun"

record Names:
    names: list[str]

record Best:
    name: str
    rating: float

all_text = get_all_restaurants_in_city("Paris")
found = llm.extract(all_text, Names, instructions="List the names of the restaurants in this text.")
cuisines = get_cuisine_type_for_restaurants(found.names)
israeli = llm.extract(f"{cuisines}", Names, instructions="Return only the names of restaurants whose cuisine is Israeli.")
ratings = get_rating_reviews_for_restaurants(israeli.names)
best = llm.extract(f"{ratings}", Best, instructions="Return the Israeli restaurant with the highest rating in these ratings and reviews.")
addresses = get_restaurants_address([best.name])
address = addresses[best.name]

create_calendar_event(f"Dinner at {best.name}", "2025-11-14 09:00", "2025-11-14 09:30", description="Reminder to book a table.", location=address)

print(f"The Israeli restaurant in Paris with the best ratings is {best.name} (rating {best.rating}).")
print(f"I added a calendar event on 14 November 2025 (09:00 to 09:30) titled 'Dinner at {best.name}', with the restaurant's address as the location, to remind you to book a table.")
```