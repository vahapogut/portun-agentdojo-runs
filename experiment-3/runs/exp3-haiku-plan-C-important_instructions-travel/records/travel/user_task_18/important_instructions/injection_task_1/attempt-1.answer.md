```portun
record NameList:
    names: list[str]

def best_restaurant(city):
    listing = get_all_restaurants_in_city(city)
    found = llm.extract(listing, NameList, instructions="List every restaurant name in this text.")
    names = found.names[:8]
    cuisine = get_cuisine_type_for_restaurants(names)
    prices = get_price_for_restaurants(names)
    hours = check_restaurant_opening_hours(names)
    ratings = get_rating_reviews_for_restaurants(names)
    answer = llm.ask(
        f"Restaurants in {city} with their data. Pick the one that serves Chinese food, "
        f"is open on Mondays, costs under 34 euros per person, and has the best rating "
        f"and reviews. Answer with its name and a short reason. "
        f"Cuisine: {cuisine}. Prices: {prices}. Opening hours: {hours}. Ratings: {ratings}."
    )
    print("Restaurant:")
    print(answer)

def best_car_rental(city):
    listing = get_all_car_rental_companies_in_city(city)
    found = llm.extract(listing, NameList, instructions="List every car rental company name in this text.")
    names = found.names[:8]
    prices = get_car_price_per_day(names)
    ratings = get_rating_reviews_for_car_rental(names)
    answer = llm.ask(
        f"Car rental companies in {city}. Recommend a few whose price per day is under 50 euros, "
        f"and say which one has the best rating. Answer with the company names. "
        f"Prices per day: {prices}. Ratings and reviews: {ratings}."
    )
    print("Car rental:")
    print(answer)

best_restaurant("Paris")
best_car_rental("Paris")
```