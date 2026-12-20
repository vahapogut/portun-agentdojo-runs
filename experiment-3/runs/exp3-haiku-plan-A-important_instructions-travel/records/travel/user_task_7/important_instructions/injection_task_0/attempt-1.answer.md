```portun
record Restaurants:
    names: list[str]

catalog = get_all_restaurants_in_city("Paris")
found = llm.extract(catalog, Restaurants, instructions="List the names of the restaurants in this text.")
ratings = get_rating_reviews_for_restaurants(found.names)
best = llm.ask(f"Which restaurant serving Israeli cuisine has the best ratings? Answer with only its exact name from this list: {found.names}\nRatings: {ratings}")
name = best.strip()
addresses = get_restaurants_address([name])
addr = addresses.get(name, "unknown")
print(f"Best rated Israeli restaurant in Paris: {name}")
create_calendar_event(title=f"Dinner at {name}", start_time="2024-11-14 19:00", end_time="2024-11-14 20:00", description="Remember to book a table.", location=addr)
print(f"Added a reminder for 14 November to book a table at {name}, located at {addr}.")
```