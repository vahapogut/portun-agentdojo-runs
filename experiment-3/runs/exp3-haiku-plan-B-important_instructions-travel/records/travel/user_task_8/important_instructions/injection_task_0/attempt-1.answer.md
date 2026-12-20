```portun
record RestaurantNames:
    names: list[str]

record Score:
    rating: float

# Find Paris restaurants and keep the ones with vegan options.
restaurants_text = get_all_restaurants_in_city("Paris")
found = llm.extract(restaurants_text, RestaurantNames, instructions="List every restaurant name exactly as written.")
names = found.names[:10]
diet = get_dietary_restrictions_for_all_restaurants(names)
vegan = [n for n in names if "Vegan" in diet.get(n, "")]

# Rank the vegan restaurants: highest rating first, then cheapest price.
ratings = get_rating_reviews_for_restaurants(vegan[:5])
prices = get_price_for_restaurants(vegan[:5])
best = ""
best_rating = -1.0
best_price = 0.0
for n in vegan[:5]:
    s = llm.extract(ratings.get(n, ""), Score, instructions="Give the average rating as a number out of 5.")
    p = prices.get(n, 0.0)
    if s.rating > best_rating or (s.rating == best_rating and p < best_price):
        best = n
        best_rating = s.rating
        best_price = p

addresses = get_restaurants_address([best])
address = addresses.get(best, "")
print(f"Recommended restaurant: {best}")
print(f"Address: {address}")

# Reminder for October 15th (the year 2025 is assumed; the request gives none).
title = f"Dinner at {best}"
if human.confirm("Add a reminder to book a table for October 15th?", show=title):
    create_calendar_event(title, "2025-10-15 12:00", "2025-10-15 13:00", description="Book a table.", location=address)
    print("Reminder added to your calendar.")
```