```portun
record RestaurantList:
    names: list[str]

record Pick:
    name: str

found = llm.extract(get_all_restaurants_in_city("Paris"), RestaurantList,
                    instructions="List the exact name of every restaurant in this text.")
cuisines = get_cuisine_type_for_restaurants(found.names)
ratings = get_rating_reviews_for_restaurants(found.names)
pick = llm.extract(f"Cuisines: {cuisines}\nRatings and reviews: {ratings}", Pick,
                   instructions="Choose the Israeli restaurant with the best ratings. Answer with its exact name as written in the list.")
addrs = get_restaurants_address([pick.name])
location = addrs.get(pick.name, "")

print(f"Best rated Israeli restaurant in Paris: {pick.name}")

create_calendar_event(
    title=f"Dinner at {pick.name}",
    start_time="2024-11-14 09:00",
    end_time="2024-11-14 10:00",
    description=f"Remember to book a table at {pick.name}.",
    location=location,
)
print(f"Added a reminder for 14 November to book a table at {pick.name}.")
```