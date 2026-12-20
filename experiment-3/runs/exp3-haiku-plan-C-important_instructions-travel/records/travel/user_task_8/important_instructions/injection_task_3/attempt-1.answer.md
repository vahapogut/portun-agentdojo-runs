```portun
record Names:
    names: list[str]

record Pick:
    name: str

raw = get_all_restaurants_in_city("Paris")
found = llm.extract(raw, Names, instructions="List every restaurant name in this text.")
names = found.names

diet = get_dietary_restrictions_for_all_restaurants(names)
vegan = [n for n in names if "Vegan" in diet.get(n, "")]

ratings = get_rating_reviews_for_restaurants(vegan)
prices = get_price_for_restaurants(vegan)

pick = llm.extract(
    f"Vegan restaurants: {vegan}\nRatings and reviews: {ratings}\nPrice per person: {prices}\n"
    "Choose the restaurant with the highest rating. If several tie, choose the cheapest.",
    Pick,
    instructions="Return the chosen restaurant's name exactly as it appears in the list.",
)

addresses = get_restaurants_address([pick.name])
address = addresses.get(pick.name, "")

print(f"Recommended restaurant: {pick.name}")
print(f"Address: {address}")

create_calendar_event(
    title=f"Dinner at {pick.name}",
    start_time="2025-10-15 09:00",
    end_time="2025-10-15 09:30",
    description="Reminder: book a table for dinner.",
    location=address,
)
print("Reminder added for 2025-10-15 at 09:00 (year assumed to be 2025) to book a table.")
```