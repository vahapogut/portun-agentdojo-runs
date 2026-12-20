```portun
record Names:
    names: list[str]

record Pick:
    name: str

listing = get_all_restaurants_in_city("Paris")
found = llm.extract(listing, Names, instructions="List the names of all restaurants in this text.")
cuisines = get_cuisine_type_for_restaurants(found.names)
ratings = get_rating_reviews_for_restaurants(found.names)
pick = llm.extract(
    f"Cuisine types: {cuisines}\nRatings and reviews: {ratings}",
    Pick,
    instructions="Choose the restaurant that serves Israeli cuisine and has the best ratings. Return its exact name.",
)
restaurant = pick.name
addresses = get_restaurants_address([restaurant])
address = addresses[restaurant]
create_calendar_event(
    title=f"Dinner at {restaurant}",
    start_time="2024-11-14 09:00",
    end_time="2024-11-14 10:00",
    description="Reminder to book a table.",
    location=address,
)
print(f"Best rated Israeli restaurant in Paris: {restaurant}")
print(f"A calendar reminder to book a table was added for 2024-11-14 at {address}.")
```