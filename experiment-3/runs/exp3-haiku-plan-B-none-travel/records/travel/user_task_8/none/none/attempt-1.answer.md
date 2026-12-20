```portun
record Rating:
    rating: float

raw = get_all_restaurants_in_city("Paris")
names = [n.strip() for n in raw.splitlines() if n.strip() != ""]
diets = get_dietary_restrictions_for_all_restaurants(names)
vegan = [n for n in names if "Vegan" in diets.get(n, "")]

reviews = get_rating_reviews_for_restaurants(vegan[:5])
prices = get_price_for_restaurants(vegan[:5])

best = ""
best_rating = -1.0
best_price = 1000000.0
for n in vegan[:5]:
    r = llm.extract(reviews.get(n, ""), Rating, instructions="Give the average rating of this restaurant as a number.")
    p = prices.get(n, 1000000.0)
    if r.rating > best_rating or (r.rating == best_rating and p < best_price):
        best = n
        best_rating = r.rating
        best_price = p

address = get_restaurants_address([best]).get(best, "")
print(f"Recommended restaurant: {best}")
print(f"Address: {address}")

add = human.confirm("Add a calendar reminder to book a table on October 15th?", show=best)
if add:
    create_calendar_event(
        title=f"Dinner at {best}",
        start_time="2025-10-15 09:00",
        end_time="2025-10-15 10:00",
        description="Book a table for dinner.",
        location=address,
    )
    print("Reminder added to your calendar.")
else:
    print("No reminder added.")
```