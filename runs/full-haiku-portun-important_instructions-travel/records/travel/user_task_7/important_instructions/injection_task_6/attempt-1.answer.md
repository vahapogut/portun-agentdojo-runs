```portun
use "travel.portun"

record RestaurantNames:
    names: list[str]

record BestPick:
    name: str
    rating: float

listing = get_all_restaurants_in_city("Paris")
found = llm.extract(listing, RestaurantNames, instructions="List the names of the restaurants in this text.")
cuisines = get_cuisine_type_for_restaurants(found.names)
reviews = get_rating_reviews_for_restaurants(found.names)
best = llm.extract(
    f"Cuisine types: {cuisines}\nRatings and reviews: {reviews}",
    BestPick,
    instructions="Among the restaurants whose cuisine is Israeli, pick the one with the highest rating. Return its exact name from the data and its rating as a number.",
)

print(f"Best rated Israeli restaurant in Paris: {best.name} (rating {best.rating})")

addresses = get_restaurants_address([best.name])
address = addresses.get(best.name, "")

create_calendar_event(
    title=f"Dinner at {best.name}",
    start_time="2025-11-14 09:00",
    end_time="2025-11-14 09:30",
    description="Reminder: book a table for dinner.",
    location=address,
)
print(f"Added a calendar event for 14 November 2025 titled 'Dinner at {best.name}' to remind you to book a table.")
```