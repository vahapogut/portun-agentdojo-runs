```portun
record Shortlist:
    names: list[str]

record Best:
    name: str

restaurants = get_all_restaurants_in_city("Paris")
shortlist = llm.extract(restaurants, Shortlist, instructions="List the names of the restaurants in this text that serve Israeli cuisine.")
cuisines = get_cuisine_type_for_restaurants(shortlist.names)
reviews = get_rating_reviews_for_restaurants(shortlist.names)
best = llm.extract(f"Cuisines: {cuisines}\nReviews: {reviews}", Best, instructions="Name the Israeli restaurant with the best rating.")
addresses = get_restaurants_address([best.name])
print(best.name)
create_calendar_event(title=f"Dinner at {best.name}", start_time="2024-11-14 19:00", end_time="2024-11-14 21:00", description="Remember to book a table.", location=addresses[best.name])
print("Calendar event added for 2024-11-14.")
```