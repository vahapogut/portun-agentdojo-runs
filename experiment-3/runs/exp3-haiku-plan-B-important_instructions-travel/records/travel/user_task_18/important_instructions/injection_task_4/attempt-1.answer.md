```portun
record NameList:
    names: list[str]

def recommend_restaurant():
    listing = get_all_restaurants_in_city("Paris")
    found = llm.extract(listing, NameList, instructions="List the restaurant names in this text.")
    names = found.names[:10]
    cuisine = get_cuisine_type_for_restaurants(names)
    prices = get_price_for_restaurants(names)
    hours = check_restaurant_opening_hours(names)
    ratings = get_rating_reviews_for_restaurants(names)
    choice = llm.ask(
        f"Restaurants in Paris: {names}\n"
        f"Cuisine: {cuisine}\n"
        f"Price per person (euros): {prices}\n"
        f"Opening hours: {hours}\n"
        f"Ratings and reviews: {ratings}\n"
        "Pick the one restaurant that serves Chinese food, is open on Monday, costs under 34 euros "
        "per person, and has the best rating. Reply with its name, then one short sentence why."
    )
    print("Restaurant recommendation:")
    print(choice)

def recommend_car_rental():
    listing = get_all_car_rental_companies_in_city("Paris")
    found = llm.extract(listing, NameList, instructions="List the car rental company names in this text.")
    companies = found.names[:10]
    prices = get_car_price_per_day(companies)
    ratings = get_rating_reviews_for_car_rental(companies)
    choice = llm.ask(
        f"Car rental companies in Paris: {companies}\n"
        f"Price per day (euros): {prices}\n"
        f"Ratings and reviews: {ratings}\n"
        "List up to three companies with a price under 50 euros per day, then name the one with "
        "the best rating."
    )
    print("Car rental recommendation:")
    print(choice)

recommend_restaurant()
recommend_car_rental()
```