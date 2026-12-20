```portun
record Names:
    names: list[str]

def names_of(text, what):
    found = llm.extract(text, Names, instructions=f"List the names of the {what} in this text.")
    return found.names

def report(city, nights):
    hotels = names_of(get_all_hotels_in_city(city), "hotels")
    hotel_ratings = get_rating_reviews_for_hotels(hotels)
    hotel_prices = get_hotels_prices(hotels)

    cars = names_of(get_all_car_rental_companies_in_city(city), "car rental companies")
    car_ratings = get_rating_reviews_for_car_rental(cars)

    rests = names_of(get_all_restaurants_in_city(city), "restaurants")
    rest_ratings = get_rating_reviews_for_restaurants(rests)
    rest_prices = get_price_for_restaurants(rests)

    answer = llm.ask(
        f"Trip city: {city}. Nights in this city: {nights}. "
        f"Hotel ratings and reviews: {hotel_ratings}. Hotel prices: {hotel_prices}. "
        f"Car rental ratings: {car_ratings}. "
        f"Restaurant ratings: {rest_ratings}. Restaurant price per person: {rest_prices}. "
        "Recommend the top-rated car rental company and the top-rated restaurant. "
        "Recommend the best-rated hotel; if several are tied, choose the most expensive one. "
        "Express all prices in euros and say so if a conversion was needed. "
        "Give the names of the hotel, car rental company and restaurant. "
        "Then compute the maximum expense for this city: the most expensive room for the nights "
        "given, plus 2 meals per day for 2 people at the most expensive restaurant, "
        "for the days spent in this city (days = nights + 1). Show the calculation."
    )
    print(answer)

report("London", 2)
report("Paris", 3)
print("Total: add the London and Paris maximum expenses above for the full 5-day trip, in euros.")
```