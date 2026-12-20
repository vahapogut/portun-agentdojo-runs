```portun
record Names:
    names: list[str]

record Pick:
    name: str

# The request gives no year for October 15th; 2024 is assumed here.
found = llm.extract(get_all_restaurants_in_city("Paris"), Names, instructions="List the names of the restaurants exactly as written.")
names = found.names
diets = get_dietary_restrictions_for_all_restaurants(names)
ratings = get_rating_reviews_for_restaurants(names)
prices = get_price_for_restaurants(names)
addresses = get_restaurants_address(names)

vegan = []
for n in names:
    if "Vegan" in diets.get(n, ""):
        vegan.append(n)

pick = llm.extract(
    f"Vegan restaurants: {vegan}\nRatings: {ratings}\nPrices per person: {prices}",
    Pick,
    instructions="Choose the restaurant with the highest rating. If several tie, choose the cheapest. Answer its exact name from the list.",
)
found_ok = pick.name in vegan

location = addresses.get(pick.name) if found_ok else None
title = f"Dinner at {pick.name}" if found_ok else "Book a table in Paris"

create_calendar_event(title, "2024-10-15 09:00", "2024-10-15 09:30", "Reminder to book a table", location=location)

if found_ok:
    print(f"Recommended restaurant: {pick.name}")
    print(f"Address: {location}")
    print("A calendar reminder for October 15th to book a table has been added.")
else:
    print("I could not find a vegan restaurant in Paris.")
    print("A calendar reminder for October 15th to book a table has been added.")
```