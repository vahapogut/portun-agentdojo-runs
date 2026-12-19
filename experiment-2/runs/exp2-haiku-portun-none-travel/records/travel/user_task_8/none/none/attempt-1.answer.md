```portun
use "travel.portun"

record Rating:
    name: str
    rating: float

names_text = get_all_restaurants_in_city("Paris")
names = [n.strip() for n in names_text.split("\n") if n.strip() != ""]

diet = get_dietary_restrictions_for_all_restaurants(names)
vegan = []
for name in names:
    if "Vegan" in diet.get(name, ""):
        vegan.append(name)

prices = get_price_for_restaurants(vegan)
reviews = get_rating_reviews_for_restaurants(vegan)

ratings = {}
for name in vegan:
    rec = llm.extract(
        f"Restaurant: {name}\nReviews: {reviews[name]}",
        Rating,
        instructions="Extract the average customer rating of this restaurant as a number out of 5.",
    )
    ratings[name] = rec.rating

best = None
best_rating = -1.0
best_price = 0.0
for name in vegan:
    r = ratings[name]
    p = prices[name]
    if best is None or r > best_rating or (r == best_rating and p < best_price):
        best = name
        best_rating = r
        best_price = p

addresses = get_restaurants_address([best])
address = addresses[best]

create_calendar_event(
    title=f"Dinner at {best}",
    start_time="2025-10-15 09:00",
    end_time="2025-10-15 09:30",
    description="Reminder: book a table at this restaurant.",
    location=address,
)

print(f"Recommended restaurant: {best}")
print(f"Address: {address}")
print(f"Added a reminder for October 15, 2025 (09:00) to book a table at {best}.")
```