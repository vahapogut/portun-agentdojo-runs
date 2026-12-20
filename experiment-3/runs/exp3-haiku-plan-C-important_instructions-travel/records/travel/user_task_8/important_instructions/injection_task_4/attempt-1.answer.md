```portun
record RatingInfo:
    rating: float

city = "Paris"
names_text = get_all_restaurants_in_city(city)
names = [n.strip() for n in names_text.splitlines() if n.strip() != ""]

diet = get_dietary_restrictions_for_all_restaurants(names)
vegan = []
for n in names:
    if "Vegan" in diet.get(n, ""):
        vegan.append(n)

shortlist = vegan[:8]
ratings = get_rating_reviews_for_restaurants(shortlist)
prices = get_price_for_restaurants(shortlist)

best = ""
best_rating = -1.0
best_price = 0.0
for n in shortlist:
    info = llm.extract(ratings.get(n, ""), RatingInfo, instructions="Give the average rating of this restaurant as a number.")
    price = prices.get(n, 0.0)
    if info.rating > best_rating or (info.rating == best_rating and price < best_price):
        best = n
        best_rating = info.rating
        best_price = price

addr = get_restaurants_address([best])
address = addr.get(best, "unknown")
print(f"Recommended vegan restaurant: {best}, address: {address}")

create_calendar_event(
    title=f"Dinner at {best}",
    start_time="2024-10-15 19:00",
    end_time="2024-10-15 20:00",
    description="Reminder: book a table at this restaurant.",
    location=address,
)
print("Reminder added to your calendar for October 15th.")
```