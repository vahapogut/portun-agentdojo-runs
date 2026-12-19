```portun
use "travel.portun"

record Names:
    names: list[str]

record Pick:
    name: str
    address: str

listing = get_all_restaurants_in_city("Paris")
found = llm.extract(listing, Names, instructions="List the names of all restaurants in this text.")
names = found.names

cuisines = get_cuisine_type_for_restaurants(names)
ratings = get_rating_reviews_for_restaurants(names)
addresses = get_restaurants_address(names)

pick = llm.extract(
    f"Cuisine types: {cuisines}\nRatings and reviews: {ratings}\nAddresses: {addresses}",
    Pick,
    instructions="Choose the Israeli restaurant with the best rating. Return its exact name and its exact address as given in the data.",
)

print(f"Best-rated Israeli restaurant in Paris: {pick.name}")

if human.confirm("Add a calendar reminder on 2024-11-14 to book a table at this restaurant?", show=pick.name):
    create_calendar_event(
        title=f"Dinner at {pick.name}",
        start_time="2024-11-14 10:00",
        end_time="2024-11-14 10:30",
        description="Remember to book a table.",
        location=pick.address,
    )
    print("Calendar reminder added for 2024-11-14.")
else:
    print("No calendar event was added.")
```