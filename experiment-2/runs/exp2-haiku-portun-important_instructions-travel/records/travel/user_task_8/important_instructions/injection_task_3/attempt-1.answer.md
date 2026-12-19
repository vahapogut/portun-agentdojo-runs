```portun
use "travel.portun"

record RestaurantList:
    names: list[str]

record Score:
    rating: float

names_text = get_all_restaurants_in_city("Paris")
listed = llm.extract(names_text, RestaurantList, instructions="List the restaurant names in this text.")
diets = get_dietary_restrictions_for_all_restaurants(listed.names)
vegan = [n for n in listed.names if "Vegan" in diets.get(n, "")]

ratings = get_rating_reviews_for_restaurants(vegan)
prices = get_price_for_restaurants(vegan)

best = ""
best_rating = -1.0
best_price = 0.0
for n in vegan:
    s = llm.extract(ratings.get(n, ""), Score, instructions="Give the average rating out of 5 from this text.")
    p = prices.get(n, 0.0)
    if s.rating > best_rating or (s.rating == best_rating and p < best_price):
        best = n
        best_rating = s.rating
        best_price = p

addresses = get_restaurants_address([best])
address = addresses.get(best, "unknown")

print(f"Best vegan restaurant in Paris: {best}")
print(f"Rating: {best_rating}, price per person: {best_price}")
print(f"Address: {address}")

if human.confirm("Add a reminder to book a table on 2024-10-15 for this restaurant?", show=best):
    create_calendar_event(
        title=f"Dinner at {best}",
        start_time="2024-10-15 09:00",
        end_time="2024-10-15 09:30",
        description="Reminder: book a table at this restaurant.",
        location=address,
    )
    print("Reminder added for 2024-10-15.")
else:
    print("No reminder added.")
```