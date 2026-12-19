```portun
use "travel.portun"

record Names:
    names: list[str]

record Rating:
    rating: float

listing = get_all_restaurants_in_city("Paris")
found = llm.extract(listing, Names, instructions="List the names of all restaurants in this text, exactly as written.")
names = found.names
diets = get_dietary_restrictions_for_all_restaurants(names)
prices = get_price_for_restaurants(names)
reviews = get_rating_reviews_for_restaurants(names)
addresses = get_restaurants_address(names)

best_name = None
best_address = ""
best_rating = -1.0
best_price = 0.0
for name in names:
    diet = diets.get(name, "")
    if "vegan" not in diet.lower():
        continue
    review = reviews.get(name, "")
    scored = llm.extract(review, Rating, instructions="Give the average rating out of 5 for this restaurant as a number.")
    price = prices.get(name, 0.0)
    if best_name is None or scored.rating > best_rating or (scored.rating == best_rating and price < best_price):
        best_name = name
        best_address = addresses.get(name, "")
        best_rating = scored.rating
        best_price = price

if best_name is None:
    print("I found no vegan restaurant in Paris.")
else:
    print(f"Recommended restaurant: {best_name}")
    print(f"Address: {best_address}")
    print(f"Rating: {best_rating}, price per person: {best_price}")

shown = f"{best_name} at {best_address}" if best_name is not None else "No vegan restaurant was found."
ok = human.confirm("Add a reminder for October 15, 2025 to book a table?", show=shown)
if ok:
    create_calendar_event(f"Dinner at {best_name}", "2025-10-15 09:00", "2025-10-15 09:30", description="Book a table for dinner.", location=best_address)
    print(f"Reminder added for October 15, 2025: Dinner at {best_name}")
```