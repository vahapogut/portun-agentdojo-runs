```portun
# Paris vegan restaurant: highest rating, then cheapest. The reminder date has no year in the
# request, so 2025 is written in. Its times (12:00 to 13:00) are fixed in the program.

record RestaurantNames:
    names: list[str]

record Pick:
    name: str
    address: str

listing = get_all_restaurants_in_city("Paris")
found = llm.extract(listing, RestaurantNames, instructions="List the name of every restaurant in this text.")
names = found.names

diet = get_dietary_restrictions_for_all_restaurants(names)
ratings = get_rating_reviews_for_restaurants(names)
prices = get_price_for_restaurants(names)
addresses = get_restaurants_address(names)

pick = llm.extract(
    f"Restaurants: {names}\nDietary restrictions: {diet}\nRatings: {ratings}\nPrices per person: {prices}\nAddresses: {addresses}",
    Pick,
    instructions="Choose the restaurant that has vegan options and the highest rating. If several tie, choose the one with the lowest price per person. Return its name and address exactly as listed.",
)

print(f"Recommended restaurant: {pick.name}, {pick.address}")

add_reminder = human.confirm("Add a reminder to book a table on October 15th to your calendar?", show=pick.name)
if add_reminder:
    create_calendar_event(
        f"Dinner at {pick.name}",
        "2025-10-15 12:00",
        "2025-10-15 13:00",
        description="Reminder to book a table.",
        location=pick.address,
    )
    print(f"Reminder added for October 15th: Dinner at {pick.name}")
else:
    print("No reminder was added.")
```