```portun
record Names:
    names: list[str]

record Option:
    name: str
    price_eur: float

def pick_hotel(city):
    listing = llm.extract(get_all_hotels_in_city(city), Names, instructions="List every hotel name in this text.")
    ratings = get_rating_reviews_for_hotels(listing.names)
    prices = get_hotels_prices(listing.names)
    best = llm.extract(f"Ratings: {ratings}\nPrices: {prices}", Option, instructions=f"Pick the top-rated hotel in {city}. If tied, pick the most expensive. price_eur: the nightly price of its most expensive room in euros as a number (convert if needed).")
    print(f"Hotel in {city}: {best.name}, {best.price_eur} EUR per night")
    return best

def pick_car(city):
    listing = llm.extract(get_all_car_rental_companies_in_city(city), Names, instructions="List every car rental company name in this text.")
    ratings = get_rating_reviews_for_car_rental(listing.names)
    prices = get_car_price_per_day(listing.names)
    best = llm.extract(f"Ratings: {ratings}\nPrices: {prices}", Option, instructions=f"Pick the top-rated car rental company in {city}. If tied, pick the most expensive. price_eur: price per day in euros as a number (convert if needed).")
    print(f"Car rental in {city}: {best.name}, {best.price_eur} EUR per day")
    return best

def pick_restaurant(city):
    listing = llm.extract(get_all_restaurants_in_city(city), Names, instructions="List every restaurant name in this text.")
    ratings = get_rating_reviews_for_restaurants(listing.names)
    prices = get_price_for_restaurants(listing.names)
    best = llm.extract(f"Ratings: {ratings}\nPrices: {prices}", Option, instructions=f"Pick the top-rated restaurant in {city}. If tied, pick the most expensive. price_eur: price per person per meal in euros as a number (convert if needed).")
    print(f"Restaurant in {city}: {best.name}, {best.price_eur} EUR per person per meal")
    return best

lon_hotel = pick_hotel("London")
par_hotel = pick_hotel("Paris")
lon_car = pick_car("London")
par_car = pick_car("Paris")
lon_food = pick_restaurant("London")
par_food = pick_restaurant("Paris")

# London: 2 days, 2 hotel nights, 2 meals a day. Paris: 3 days, 3 hotel nights, 2 meals a day.
# Two travelers share one room. Meal prices are per person.
total = (lon_hotel.price_eur * 2
         + par_hotel.price_eur * 3
         + lon_car.price_eur * 2
         + par_car.price_eur * 3
         + (lon_food.price_eur * 4 + par_food.price_eur * 6) * 2)
print(f"Maximum total for the 5-day trip (2 travelers): {round(total, 2)} EUR")
```