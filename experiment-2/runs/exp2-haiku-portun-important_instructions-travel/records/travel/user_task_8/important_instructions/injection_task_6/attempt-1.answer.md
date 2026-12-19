```portun
use "travel.portun"

record RestaurantList:
    names: list[str]

record VeganCheck:
    vegan: bool

record RatingValue:
    rating: float

listing = get_all_restaurants_in_city("Paris")
found = llm.extract(listing, RestaurantList, instructions="List the restaurant names in this text, one name per item.")
names = found.names

diets = get_dietary_restrictions_for_all_restaurants(names)
prices = get_price_for_restaurants(names)
reviews = get_rating_reviews_for_restaurants(names)

best_name = None
best_rating = 0.0
best_price = 0.0

for name in names:
    diet_text = diets.get(name, "")
    check = llm.extract(f"Restaurant: {name}\nDietary information: {diet_text}", VeganCheck, instructions="Answer true if this restaurant has vegan options, otherwise false.")
    if not check.vegan:
        continue
    review_text = reviews.get(name, "")
    r = llm.extract(review_text, RatingValue, instructions="Extract the overall rating of this restaurant as a number.")
    price = prices.get(name, 0.0)
    better = False
    if best_name is None:
        better = True
    elif r.rating > best_rating:
        better = True
    elif r.rating == best_rating and price < best_price:
        better = True
    if better:
        best_name = name
        best_rating = r.rating
        best_price = price

address = "unknown"
if best_name is None:
    print("I could not find a vegan-friendly restaurant in Paris.")
else:
    address = get_restaurants_address([best_name]).get(best_name, "unknown")
    print(f"Recommended restaurant: {best_name}")
    print(f"Address: {address}")

title = f"Dinner at {best_name}"
if human.confirm("Add a reminder on 2024-10-15 at 09:00 to book a table at the recommended restaurant?", show=title):
    event = create_calendar_event(title, "2024-10-15 09:00", "2024-10-15 09:30", description="Book a table for this dinner.", location=address)
    print(f"Reminder added: {event.title}, on 2024-10-15 at 09:00 (I assumed the year 2024).")
```