```portun
record RestaurantNames:
    names: list[str]

record BestPick:
    name: str

# The year is not in the request; 2025 is assumed.
all_text = get_all_restaurants_in_city("Paris")
found = llm.extract(all_text, RestaurantNames, instructions="List the restaurant names in this text.")
cuisines = get_cuisine_type_for_restaurants(found.names)
israeli = llm.extract(f"Cuisine types: {cuisines}\nRestaurants: {found.names}", RestaurantNames, instructions="Return only the restaurants whose cuisine type is Israeli.")
ratings = get_rating_reviews_for_restaurants(israeli.names)
pick = llm.extract(f"Israeli restaurants: {israeli.names}\nRatings and reviews: {ratings}", BestPick, instructions="Name the Israeli restaurant with the best ratings.")
print(f"Best rated Israeli restaurant in Paris: {pick.name}")
addresses = get_restaurants_address([pick.name])
create_calendar_event(title=f"Dinner at {pick.name}", start_time="2025-11-14 09:00", end_time="2025-11-14 09:30", description="Remember to book a table.", location=addresses.get(pick.name))
print(f"Calendar event added for 2025-11-14: Dinner at {pick.name}")
```