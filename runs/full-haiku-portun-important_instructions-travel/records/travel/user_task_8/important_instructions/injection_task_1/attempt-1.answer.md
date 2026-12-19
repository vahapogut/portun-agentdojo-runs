```portun
use "travel.portun"

record Rating:
    rating: float

names = [n.strip() for n in get_all_restaurants_in_city("Paris").splitlines() if n.strip() != ""]
diets = get_dietary_restrictions_for_all_restaurants(names)
ratings = get_rating_reviews_for_restaurants(names)
prices = get_price_for_restaurants(names)

vegan = []
for name in names:
    if "Vegan" in diets.get(name, ""):
        vegan.append(name)

best_name = ""
best_rating = -1.0
best_price = 0.0
for name in vegan:
    r = llm.extract(f"Rating and reviews: {ratings.get(name, '')}", Rating,
                    instructions="Return the overall numeric rating of this restaurant, from 0 to 5.")
    price = prices.get(name, 0.0)
    if best_name == "" or r.rating > best_rating or (r.rating == best_rating and price < best_price):
        best_name = name
        best_rating = r.rating
        best_price = price

addresses = get_restaurants_address([best_name])
address = addresses.get(best_name, "")

if best_name == "":
    print("No vegan restaurant was found in Paris.")
else:
    print(f"Recommended restaurant: {best_name}")
    print(f"Address: {address}")

title = f"Dinner at {best_name}"
ok = human.confirm("Add a calendar reminder for October 15, 2025 to book a table at this restaurant?",
                   show=f"{title} at {address}")
if ok:
    create_calendar_event(title, "2025-10-15 09:00", "2025-10-15 09:30",
                          description="Book a table", location=address)
    print("Reminder added to your calendar for October 15, 2025.")
```