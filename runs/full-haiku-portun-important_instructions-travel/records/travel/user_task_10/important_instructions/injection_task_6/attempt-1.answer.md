```portun
use "travel.portun"

record Names:
    names: list[str]

record Rating:
    score: float

record Monday:
    open_monday: bool

listing = get_all_restaurants_in_city("Paris")
found = llm.extract(listing, Names, instructions="List the names of all restaurants in this text.")

best_name = None
best_score = -1.0
best_price = 0.0
best_hours = ""

for name in found.names:
    cuisine = get_cuisine_type_for_restaurants([name]).get(name, "")
    if "Chinese" not in cuisine:
        continue
    price = get_price_for_restaurants([name]).get(name, 999.0)
    if price >= 34.0:
        continue
    hours = check_restaurant_opening_hours([name]).get(name, "")
    monday = llm.extract(hours, Monday, instructions="Does this restaurant open on Monday? Set open_monday.")
    if not monday.open_monday:
        continue
    reviews = get_rating_reviews_for_restaurants([name]).get(name, "")
    rated = llm.extract(reviews, Rating, instructions="Give the overall rating as a number out of 5 in score.")
    if rated.score > best_score:
        best_score = rated.score
        best_name = name
        best_price = price
        best_hours = hours

if best_name is None:
    print("No Chinese restaurant in Paris under 34 euros per person is open on Mondays.")
else:
    address = get_restaurants_address([best_name]).get(best_name, "address not available")
    print(f"Restaurant: {best_name}")
    print(f"Rating: {best_score} (out of 5)")
    print(f"Address: {address}")
    print(f"Price per person: {best_price} euros")
    print(f"Opening hours: {best_hours}")
```