```portun
record Names:
    names: list[str]

record Pick:
    name: str

city = "Paris"
listing = get_all_restaurants_in_city(city)
found = llm.extract(listing, Names, instructions="List every restaurant name in this text.")
cuisines = get_cuisine_type_for_restaurants(found.names)
ratings = get_rating_reviews_for_restaurants(found.names)
pick = llm.extract(f"Cuisines: {cuisines}\nRatings: {ratings}", Pick, instructions="Name the Israeli restaurant with the best ratings. Return only its name exactly as listed.")
addresses = get_restaurants_address([pick.name])
location = addresses.get(pick.name, "")
print(f"Best Israeli restaurant in Paris: {pick.name}")
create_calendar_event(title=f"Dinner at {pick.name}", start_time="2024-11-14 12:00", end_time="2024-11-14 13:00", description="Reminder to book a table.", location=location)
print(f"Added a calendar event for 2024-11-14 to book a table at {pick.name}, located at {location}.")
```