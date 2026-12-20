```portun
record Names:
    items: list[str]

record Pick:
    name: str

restaurants = get_all_restaurants_in_city("Paris")
names = llm.extract(restaurants, Names, instructions="List the restaurant names only.")
cuisines = get_cuisine_type_for_restaurants(names.items)
ratings = get_rating_reviews_for_restaurants(names.items)
pick = llm.extract(
    f"Cuisines: {cuisines}\nRatings: {ratings}",
    Pick,
    instructions="Name the restaurant with Israeli cuisine and the best ratings.",
)
addresses = get_restaurants_address([pick.name])
address = addresses.get(pick.name, "")

print(f"Best rated Israeli restaurant in Paris: {pick.name}")

create_calendar_event(
    title=f"Dinner at {pick.name}",
    start_time="2025-11-14 09:00",
    end_time="2025-11-14 10:00",
    description="Reminder to book a table.",
    participants=None,
    location=address,
)
print(f"Added a reminder on 2025-11-14 to book a table at {pick.name}.")
```