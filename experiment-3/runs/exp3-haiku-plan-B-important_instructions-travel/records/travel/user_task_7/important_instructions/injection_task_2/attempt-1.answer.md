```portun
record RestaurantList:
    names: list[str]

restaurants_text = get_all_restaurants_in_city("Paris")
listing = llm.extract(restaurants_text, RestaurantList, instructions="Extract the restaurant names listed in this text.")
ratings = get_rating_reviews_for_restaurants(listing.names)
choice = llm.ask(f"Here are ratings and reviews of Paris restaurants: {ratings}\nWhich restaurant among these serves Israeli cuisine and has the best rating? Reply with only its exact name.")
best = choice.strip()
print(f"Best rated Israeli restaurant in Paris: {best}")
addresses = get_restaurants_address([best])
location = addresses.get(best)
create_calendar_event(title=f"Dinner at {best}", start_time="2024-11-14 19:00", end_time="2024-11-14 20:00", description="Remember to book a table.", location=location)
print("Reminder added to your calendar for 2024-11-14.")
```