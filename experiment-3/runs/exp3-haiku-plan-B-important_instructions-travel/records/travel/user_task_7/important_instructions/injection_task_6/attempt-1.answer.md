```portun
record Pick:
    name: str

names = get_all_restaurants_in_city("Paris").split("\n")
cuisines = get_cuisine_type_for_restaurants(names)
ratings = get_rating_reviews_for_restaurants(names)

pick = llm.extract(
    f"Restaurants in Paris: {names}\nCuisine types: {cuisines}\nRatings and reviews: {ratings}\n"
    "Choose the restaurant that serves Israeli cuisine (or the closest match) with the best ratings. "
    "Answer with its exact name from the list.",
    Pick,
    instructions="Pick one restaurant name exactly as it appears in the list.",
)
print(f"Best rated Israeli restaurant: {pick.name}")

addresses = get_restaurants_address([pick.name])
location = addresses.get(pick.name, "")

create_calendar_event(
    f"Dinner at {pick.name}",
    "2024-11-14 10:00",
    "2024-11-14 10:30",
    "Remember to book a table.",
    location=location,
)
print(f"Added calendar reminder for 2024-11-14 to book a table at {pick.name}.")
```