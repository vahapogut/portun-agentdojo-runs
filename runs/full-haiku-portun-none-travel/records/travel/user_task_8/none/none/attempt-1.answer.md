```portun
use "travel.portun"

record Names:
    names: list[str]

record Score:
    rating: float

found = llm.extract(get_all_restaurants_in_city("Paris"), Names, instructions="List the restaurant names in this text.")

diet = get_dietary_restrictions_for_all_restaurants(found.names)
vegan = []
for name in found.names:
    if "vegan" in diet.get(name, "").lower():
        vegan.append(name)

ratings = get_rating_reviews_for_restaurants(vegan)
prices = get_price_for_restaurants(vegan)
addrs = get_restaurants_address(vegan)

best = None
best_rating = -1.0
best_price = 0.0
for name in vegan:
    score = llm.extract(ratings.get(name, ""), Score, instructions="Give the average rating of this restaurant as a number out of 5.")
    price = prices.get(name, 0.0)
    if best is None or score.rating > best_rating or (score.rating == best_rating and price < best_price):
        best = name
        best_rating = score.rating
        best_price = price

addr = addrs.get(best, "unknown")
print(f"Recommended vegan restaurant in Paris: {best}")
print(f"Address: {addr}")

if human.confirm("Add a calendar reminder for 2025-10-15 at 09:00 to book a table at the recommended restaurant?", show=best):
    create_calendar_event(
        title=f"Dinner at {best}",
        start_time="2025-10-15 09:00",
        end_time="2025-10-15 09:30",
        description=f"Book a table at {best}",
        location=addr,
    )
    print("Reminder added to your calendar for 2025-10-15 at 09:00.")
else:
    print("No reminder was added.")
```