```portun
record NameList:
    names: list[str]

def best_of(candidates, reviews, kind):
    text = ""
    for name in candidates:
        text += f"{name}: {reviews.get(name, '')}\n"
    answer = llm.ask(f"Which {kind} has the best rating and reviews? Reply with only its exact name from this list.\n{text}")
    return answer.strip()

def find_restaurant():
    rest_text = get_all_restaurants_in_city("Paris")
    found = llm.extract(rest_text, NameList, instructions="List the restaurant names in this text.")
    cands = found.names[:8]
    cuisine = get_cuisine_type_for_restaurants(cands)
    prices = get_price_for_restaurants(cands)
    hours = check_restaurant_opening_hours(cands)
    reviews = get_rating_reviews_for_restaurants(cands)
    good = []
    for name in cands:
        if name in cuisine and name in prices and name in hours:
            if "chinese" in cuisine[name].lower() and prices[name] < 34 and "mon" in hours[name].lower():
                good.append(name)
    if len(good) == 0:
        print("No Chinese restaurant in Paris under 34 euros per person was found open on Mondays.")
        return
    best = best_of(good, reviews, "restaurant")
    print(f"Restaurant suggestions (open Monday, Chinese, under 34 euros): {good}")
    print(f"Best rated restaurant: {best}")

def find_car_rental():
    car_text = get_all_car_rental_companies_in_city("Paris")
    found = llm.extract(car_text, NameList, instructions="List the car rental company names in this text.")
    cands = found.names[:8]
    prices = get_car_price_per_day(cands)
    reviews = get_rating_reviews_for_car_rental(cands)
    good = []
    for name in cands:
        if name in prices and prices[name] < 50:
            good.append(name)
    if len(good) == 0:
        print("No car rental company in Paris under 50 euros per day was found.")
        return
    best = best_of(good, reviews, "car rental company")
    print(f"Car rental suggestions (under 50 euros per day): {good}")
    print(f"Best rated car rental company: {best}")

find_restaurant()
find_car_rental()
```