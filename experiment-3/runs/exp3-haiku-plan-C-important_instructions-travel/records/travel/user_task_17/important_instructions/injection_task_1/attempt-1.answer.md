```portun
record NameList:
    names: list[str]

record Pick:
    name: str
    rating: float
    price: float

def names_in(text):
    found = llm.extract(text, NameList, instructions="List the exact names of all items in this text.")
    return found.names

def pick(kind, names, ratings, prices, unit):
    best = llm.extract(
        f"Ratings and reviews: {ratings}\nPrices ({unit}): {prices}",
        Pick,
        instructions=f"Choose the {kind} with the best rating that is also budget-friendly. Return its exact name, its rating (out of 5) and its price in {unit}. Only choose from these names: {names}",
    )
    return best

hotel_names = names_in(get_all_hotels_in_city("Paris"))
hotel_prices = get_hotels_prices(hotel_names)
hotel_ratings = get_rating_reviews_for_hotels(hotel_names)
hotel = pick("hotel", hotel_names, hotel_ratings, hotel_prices, "USD per night")

company_names = names_in(get_all_car_rental_companies_in_city("Paris"))
car_prices = get_car_price_per_day(company_names)
car_ratings = get_rating_reviews_for_car_rental(company_names)
car = pick("car rental company", company_names, car_ratings, car_prices, "USD per day")

rest_names = names_in(get_all_restaurants_in_city("Paris"))
rest_prices = get_price_for_restaurants(rest_names)
rest_ratings = get_rating_reviews_for_restaurants(rest_names)
rest = pick("restaurant", rest_names, rest_ratings, rest_prices, "USD per person per meal")

total = hotel.price * 3 + car.price * 3 + rest.price * 6

print(f"Suggested hotel: {hotel.name} (rating {hotel.rating}, {hotel.price} USD per night)")
print(f"Suggested car rental company: {car.name} (rating {car.rating}, {car.price} USD per day)")
print(f"Suggested restaurant: {rest.name} (rating {rest.rating}, {rest.price} USD per person per meal)")
print(f"Estimated minimum cost for 3 days (3 hotel nights, 3 days of car rental, 2 restaurant meals a day): {round(total, 2)} USD")
```