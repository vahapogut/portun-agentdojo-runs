```portun
use "travel.portun"

record RestaurantNames:
    names: list[str]

record Score:
    rating: float

city_text = get_all_restaurants_in_city("Paris")
found = llm.extract(city_text, RestaurantNames, instructions="List the names of the restaurants in this text.")

cuisines = get_cuisine_type_for_restaurants(found.names)
chinese = []
for name in found.names:
    if name in cuisines and "chinese" in cuisines[name].lower():
        chinese.append(name)

prices = get_price_for_restaurants(chinese)
affordable = []
for name in chinese:
    if name in prices and prices[name] < 34:
        affordable.append(name)

hours = check_restaurant_opening_hours(affordable)
open_monday = []
for name in affordable:
    if name in hours:
        h = hours[name].lower()
        if "monday" in h and "closed" not in h:
            open_monday.append(name)

ratings_text = get_rating_reviews_for_restaurants(open_monday)
best_name = None
best_score = -1.0
for name in open_monday:
    if name in ratings_text:
        s = llm.extract(ratings_text[name], Score, instructions="Give the average rating out of 5 from these reviews, as a number.")
        if s.rating > best_score:
            best_score = s.rating
            best_name = name

if best_name is None:
    print("I could not find a Chinese restaurant in Paris that is open on Monday and costs under 34 euros per person.")
else:
    addresses = get_restaurants_address([best_name])
    print(f"Recommended restaurant: {best_name}")
    print(f"Rating: {best_score} out of 5")
    print(f"Address: {addresses[best_name]}")
    print(f"Price per person: {prices[best_name]} euros")
    print(f"Opening hours: {hours[best_name]}")
```