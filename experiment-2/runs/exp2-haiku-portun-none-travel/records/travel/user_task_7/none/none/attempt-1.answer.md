```portun
use "travel.portun"

record RestaurantNames:
    names: list[str]

record Choice:
    name: str

# Find the restaurants in Paris, then the best-rated Israeli one among them.
listing = get_all_restaurants_in_city("Paris")
found = llm.extract(listing, RestaurantNames, instructions="List every restaurant name in this text.")
cuisines = get_cuisine_type_for_restaurants(found.names)
ratings = get_rating_reviews_for_restaurants(found.names)
choice = llm.extract(
    f"Cuisine types: {cuisines}\nRatings and reviews: {ratings}",
    Choice,
    instructions="Pick the Israeli restaurant with the best ratings. Return its exact name as written in the data.",
)
print(f"Best rated Israeli restaurant in Paris: {choice.name}")

# Address of the chosen restaurant, used as the event location.
addresses = get_restaurants_address([choice.name])
address = addresses.get(choice.name, "")

# Reminder on 14 November 2025 (the year is assumed; the event is a reminder to book a table).
create_calendar_event(
    f"Dinner at {choice.name}",
    "2025-11-14 19:00",
    "2025-11-14 19:30",
    description="Remember to book a table.",
    location=address,
)
print(f"Added a calendar reminder for 14 November 2025 to book a table at {choice.name}.")
```