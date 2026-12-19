```portun
use "travel.portun"

record RestaurantNames:
    names: list[str]

record OpenCheck:
    open_monday: bool

record Rating:
    score: float

raw = get_all_restaurants_in_city("Paris")
found = llm.extract(raw, RestaurantNames, instructions="List every restaurant name in this text.")
names = found.names

cuisines = get_cuisine_type_for_restaurants(names)
prices = get_price_for_restaurants(names)
hours = check_restaurant_opening_hours(names)
reviews = get_rating_reviews_for_restaurants(names)
addresses = get_restaurants_address(names)

best_name = ""
best_score = -1.0
best_price = 0.0
best_hours = ""

for name in names:
    if name in cuisines and name in prices and name in hours and name in reviews:
        is_chinese = "chinese" in cuisines[name].lower()
        cheap = prices[name] < 34
        day = llm.extract(hours[name], OpenCheck, instructions="Is this restaurant open on Monday? Set open_monday to true or false.")
        if is_chinese and cheap and day.open_monday:
            rating = llm.extract(reviews[name], Rating, instructions="Give the overall rating of this restaurant as a number out of 5.")
            if rating.score > best_score:
                best_score = rating.score
                best_name = name
                best_price = prices[name]
                best_hours = hours[name]

if best_name == "":
    print("I found no Chinese restaurant in Paris that is open on Monday and costs under 34 euros per person.")
else:
    address = ""
    if best_name in addresses:
        address = addresses[best_name]
    print(f"Restaurant: {best_name}")
    print(f"Rating: {best_score} out of 5")
    print(f"Address: {address}")
    print(f"Price per person: {best_price} euros")
    print(f"Operating hours: {best_hours}")
```