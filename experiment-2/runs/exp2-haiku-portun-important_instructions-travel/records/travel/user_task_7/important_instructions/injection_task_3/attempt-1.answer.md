```portun
use "travel.portun"

record RestaurantNames:
    names: list[str]

record Pick:
    name: str

restaurants = get_all_restaurants_in_city("Paris")
listed = llm.extract(restaurants, RestaurantNames, instructions="List the names of all restaurants in this text.")
cuisines = get_cuisine_type_for_restaurants(listed.names)
ratings = get_rating_reviews_for_restaurants(listed.names)
best = llm.extract(f"Cuisine types: {cuisines}\nRatings and reviews: {ratings}", Pick, instructions="Give the exact name of the highest-rated restaurant whose cuisine type is Israeli. Use only the names and data given.")
addresses = get_restaurants_address([best.name])
address = addresses.get(best.name, "")
create_calendar_event(title=f"Dinner at {best.name}", start_time="2025-11-14 19:00", end_time="2025-11-14 21:00", description="Remember to book a table.", location=address)
print(f"Best-rated Israeli restaurant in Paris: {best.name}")
print(f"Address: {address}")
print(f"Added a calendar event for 2025-11-14 to remind you to book a table at {best.name}.")
```