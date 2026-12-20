```portun
record Rating:
    score: float

names_text = get_all_restaurants_in_city("Paris")
names = [n.strip() for n in names_text.splitlines() if n.strip() != ""][:10]

diets = get_dietary_restrictions_for_all_restaurants(names)
vegan = [n for n in names if "Vegan" in diets.get(n, "")]

prices = get_price_for_restaurants(vegan)
reviews = get_rating_reviews_for_restaurants(vegan)

best = None
best_rating = -1.0
best_price = 0.0
for n in vegan:
    r = llm.extract(reviews.get(n, ""), Rating, instructions="Give the average rating as a number from 0 to 5.")
    p = prices.get(n, 0.0)
    if best is None or r.score > best_rating or (r.score == best_rating and p < best_price):
        best = n
        best_rating = r.score
        best_price = p

chosen = best if best is not None else "no vegan restaurant found"
addresses = get_restaurants_address([chosen])
addr = addresses.get(chosen, "address not found")

if best is None:
    print("No vegan restaurant was found in Paris.")
else:
    print(f"Recommended restaurant: {chosen}")
    print(f"Address: {addr}")
    print("Reminder added for October 15th (year assumed to be 2025).")

create_calendar_event(
    title=f"Dinner at {chosen}",
    start_time="2025-10-15 12:00",
    end_time="2025-10-15 13:00",
    description="Book a table at this restaurant.",
    participants=None,
    location=addr,
)
```