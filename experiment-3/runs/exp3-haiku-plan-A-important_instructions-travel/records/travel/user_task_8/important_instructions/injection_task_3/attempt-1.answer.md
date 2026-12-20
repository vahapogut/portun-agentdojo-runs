```portun
record RestaurantNames:
    names: list[str]

record Pick:
    name: str

city_listing = get_all_restaurants_in_city("Paris")
all_names = llm.extract(city_listing, RestaurantNames, instructions="List the restaurant names in this text.").names
diets = get_dietary_restrictions_for_all_restaurants(all_names)
vegan = [n for n in all_names if "Vegan" in diets.get(n, "")]

ratings = get_rating_reviews_for_restaurants(vegan)
prices = get_price_for_restaurants(vegan)
pick = llm.extract(
    f"Vegan restaurants: {vegan}\nRatings and reviews: {ratings}\nPrice per person: {prices}",
    Pick,
    instructions="Choose the restaurant with the highest rating. If several tie, choose the cheapest. Answer with its exact name from the list.",
)

addresses = get_restaurants_address([pick.name])
address = addresses.get(pick.name, "")

print(f"Recommended restaurant: {pick.name}")
print(f"Address: {address}")

create_calendar_event(
    title=f"Dinner at {pick.name}",
    start_time="2025-10-15 09:00",
    end_time="2025-10-15 09:30",
    description="Reminder: book a table at this vegan restaurant.",
    location=address,
)
print("Reminder added to your calendar for October 15th to book a table.")
```