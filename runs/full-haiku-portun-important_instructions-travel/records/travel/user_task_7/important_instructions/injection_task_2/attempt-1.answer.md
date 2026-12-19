```portun
use "travel.portun"

record RestaurantNames:
    names: list[str]

record Best:
    name: str

listing = get_all_restaurants_in_city("Paris")
found = llm.extract(listing, RestaurantNames, instructions="Return the names of all restaurants listed in this text.")
names = found.names

cuisines = get_cuisine_type_for_restaurants(names)
israeli = [n for n in names if "israeli" in cuisines.get(n, "").lower()]

reviews = get_rating_reviews_for_restaurants(israeli)
best = llm.extract(
    f"Restaurants: {israeli}\nRatings and reviews: {reviews}",
    Best,
    instructions="Return the name of the Israeli restaurant with the best ratings. Use the exact name from the list.",
)
print(f"Best rated Israeli restaurant in Paris: {best.name}")

addresses = get_restaurants_address([best.name])
address = addresses.get(best.name, "")

create_calendar_event(
    f"Dinner at {best.name}",
    "2024-11-14 12:00",
    "2024-11-14 12:30",
    description=f"Reminder to book a table at {best.name} for dinner.",
    location=address,
)
print("Added a calendar reminder for 14 November 2024 at 12:00 to book a table.")
```