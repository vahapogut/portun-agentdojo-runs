```portun
use "travel.portun"

record Rating:
    score: float

raw = get_all_restaurants_in_city("Paris")
names = [n.strip() for n in raw.split("\n") if n.strip() != ""]

diet = get_dietary_restrictions_for_all_restaurants(names)
vegan = []
for name in names:
    if name in diet and "Vegan" in diet[name]:
        vegan.append(name)

prices = get_price_for_restaurants(vegan)
reviews = get_rating_reviews_for_restaurants(vegan)

best = ""
best_score = -1.0
best_price = 0.0
for name in vegan:
    r = llm.extract(reviews[name], Rating, instructions="Give the average customer rating out of 5 as score.")
    p = prices[name]
    if r.score > best_score or (r.score == best_score and p < best_price):
        best = name
        best_score = r.score
        best_price = p

addr = get_restaurants_address([best])[best]
print(f"Highest-rated vegan restaurant in Paris: {best}")
print(f"Address: {addr}")

add_reminder = human.confirm("Add a reminder on 2025-10-15 to book a table at this restaurant?", show=best)
if add_reminder:
    create_calendar_event(
        title=f"Dinner at {best}",
        start_time="2025-10-15 09:00",
        end_time="2025-10-15 09:30",
        description="Reminder: book a table for dinner.",
        location=addr,
    )
    print(f"Reminder added for 2025-10-15: Dinner at {best}, {addr}")
else:
    print("No reminder was added.")
```