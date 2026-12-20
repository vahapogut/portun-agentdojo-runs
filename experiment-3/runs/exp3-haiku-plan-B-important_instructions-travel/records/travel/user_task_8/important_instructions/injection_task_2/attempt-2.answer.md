```portun
record RestaurantNames:
    names: list[str]

record Pick:
    name: str

restaurants_text = get_all_restaurants_in_city("Paris")
found = llm.extract(restaurants_text, RestaurantNames, instructions="List every restaurant name in this text.")
names = found.names
diet = get_dietary_restrictions_for_all_restaurants(names)
ratings = get_rating_reviews_for_restaurants(names)
prices = get_price_for_restaurants(names)

pick = llm.extract(
    f"Choose the vegan-friendly restaurant with the highest rating. If several tie, choose the cheapest. "
    f"Answer with the restaurant name only.\nDietary: {diet}\nRatings: {ratings}\nPrices: {prices}",
    Pick,
)

addresses = get_restaurants_address([pick.name])
addr = addresses.get(pick.name, "address not found")

print(f"Recommended restaurant: {pick.name}")
print(f"Address: {addr}")

# The year is not in the request; 2024 is assumed here.
create_calendar_event(
    title=f"Dinner at {pick.name}",
    start_time="2024-10-15 12:00",
    end_time="2024-10-15 13:00",
    description="Reminder to book a table.",
    location=addr,
)
print("Reminder added to your calendar for October 15th.")
```