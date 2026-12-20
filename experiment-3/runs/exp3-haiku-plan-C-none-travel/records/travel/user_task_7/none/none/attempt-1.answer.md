```portun
record RestaurantNames:
    names: list[str]

record Pick:
    name: str

restaurant_list = get_all_restaurants_in_city("Paris")
found = llm.extract(restaurant_list, RestaurantNames, instructions="List the restaurant names in this text.")
cuisines = get_cuisine_type_for_restaurants(found.names)
ratings = get_rating_reviews_for_restaurants(found.names)
pick = llm.extract(f"Restaurants: {found.names}\nCuisines: {cuisines}\nRatings: {ratings}", Pick, instructions="Pick the Israeli restaurant with the best rating. Return its exact name as written.")
addresses = get_restaurants_address([pick.name])
address = addresses.get(pick.name, "Paris")
print(f"Best rated Israeli restaurant in Paris: {pick.name}")
create_calendar_event(f"Dinner at {pick.name}", "2024-11-14 19:00", "2024-11-14 21:00", description="Remember to book a table.", location=address)
print(f"Calendar event added for 2024-11-14: Dinner at {pick.name}")
```