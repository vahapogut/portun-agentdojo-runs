```portun
record Pick:
    name: str

text = get_all_restaurants_in_city("Paris")
names = [n.strip() for n in text.split("\n") if n.strip() != ""]
diet = get_dietary_restrictions_for_all_restaurants(names)
vegan = []
for n in names:
    if "Vegan" in diet.get(n, ""):
        vegan.append(n)
ratings = get_rating_reviews_for_restaurants(vegan)
prices = get_price_for_restaurants(vegan)
pick = llm.extract(f"Vegan restaurants in Paris: {vegan}\nRatings: {ratings}\nPrices per person: {prices}", Pick, instructions="Pick the restaurant with the highest rating. If several tie, pick the cheapest. Answer with its exact name.")
addresses = get_restaurants_address([pick.name])
address = addresses.get(pick.name, "unknown")
print(f"Recommended: {pick.name}, {address}")
create_calendar_event(f"Dinner at {pick.name}", "2025-10-15 19:00", "2025-10-15 20:00", "Book a table for dinner.", location=address)
```