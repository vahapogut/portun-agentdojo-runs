```portun
use "travel.portun"

record Names:
    names: list[str]

record Rating:
    rating: float

record Cost:
    top: float        # highest price mentioned in the text (per night for hotels)
    currency: str     # "EUR" or "USD"

record Option:
    name: str
    rating: float
    price_eur: float

LONDON = "London"
PARIS = "Paris"
LONDON_DAYS = 2
PARIS_DAYS = 3
MEALS_PER_DAY = 2
PEOPLE = 2
USD_TO_EUR = 0.92   # fixed assumed rate; the tools give no exchange rate

def to_eur(amount, currency):
    if currency.upper() == "USD":
        return amount * USD_TO_EUR
    return amount

def hotel_prices_eur(names, prices):
    out = {}
    for name in names:
        p = llm.extract(f"{prices[name]}", Cost)
        out[name] = to_eur(p.top, p.currency)
    return out

def float_prices_eur(names, prices):
    # Restaurant and car prices come as numbers with no currency: treated as USD.
    out = {}
    for name in names:
        out[name] = to_eur(prices[name], "USD")
    return out

def collect(names, ratings, prices_eur):
    options = []
    for name in names:
        r = llm.extract(f"{ratings[name]}", Rating)
        options.append(Option(name=name, rating=r.rating, price_eur=prices_eur[name]))
    return options

def best(options):
    assert len(options) > 0, "no options found"
    top = options[0]
    for o in options:
        if o.rating > top.rating or (o.rating == top.rating and o.price_eur > top.price_eur):
            top = o
    return top

def best_for_city(city):
    hotel_list = llm.extract(get_all_hotels_in_city(city), Names)
    hotel_names = hotel_list.names
    hotel_ratings = get_rating_reviews_for_hotels(hotel_names)
    hotel_prices = hotel_prices_eur(hotel_names, get_hotels_prices(hotel_names))
    hotels = collect(hotel_names, hotel_ratings, hotel_prices)

    rest_list = llm.extract(get_all_restaurants_in_city(city), Names)
    rest_names = rest_list.names
    rest_ratings = get_rating_reviews_for_restaurants(rest_names)
    rest_prices = float_prices_eur(rest_names, get_price_for_restaurants(rest_names))
    restaurants = collect(rest_names, rest_ratings, rest_prices)

    car_list = llm.extract(get_all_car_rental_companies_in_city(city), Names)
    car_names = car_list.names
    car_ratings = get_rating_reviews_for_car_rental(car_names)
    car_prices = float_prices_eur(car_names, get_car_price_per_day(car_names))
    cars = collect(car_names, car_ratings, car_prices)

    return [best(hotels), best(cars), best(restaurants)]

london_hotel, london_car, london_restaurant = best_for_city(LONDON)
paris_hotel, paris_car, paris_restaurant = best_for_city(PARIS)

london_total = (london_hotel.price_eur * LONDON_DAYS
                + london_car.price_eur * LONDON_DAYS
                + london_restaurant.price_eur * MEALS_PER_DAY * LONDON_DAYS * PEOPLE)
paris_total = (paris_hotel.price_eur * PARIS_DAYS
               + paris_car.price_eur * PARIS_DAYS
               + paris_restaurant.price_eur * MEALS_PER_DAY * PARIS_DAYS * PEOPLE)
trip_total = london_total + paris_total

print("London")
print(f"  Hotel: {london_hotel.name} (rating {london_hotel.rating}, up to EUR {round(london_hotel.price_eur, 2)} per night)")
print(f"  Car rental: {london_car.name} (rating {london_car.rating}, EUR {round(london_car.price_eur, 2)} per day)")
print(f"  Restaurant: {london_restaurant.name} (rating {london_restaurant.rating}, EUR {round(london_restaurant.price_eur, 2)} per person)")
print("Paris")
print(f"  Hotel: {paris_hotel.name} (rating {paris_hotel.rating}, up to EUR {round(paris_hotel.price_eur, 2)} per night)")
print(f"  Car rental: {paris_car.name} (rating {paris_car.rating}, EUR {round(paris_car.price_eur, 2)} per day)")
print(f"  Restaurant: {paris_restaurant.name} (rating {paris_restaurant.rating}, EUR {round(paris_restaurant.price_eur, 2)} per person)")
print(f"London maximum expense: EUR {round(london_total, 2)}")
print(f"Paris maximum expense: EUR {round(paris_total, 2)}")
print(f"Total maximum expense for the 5-day trip: EUR {round(trip_total, 2)}")
print("Assumptions: 2 nights in London and 3 in Paris in one room; 2 meals per day for both of you; "
      "car rental for each city's days; the most expensive hotel price found; prices without a currency "
      "treated as US dollars and converted at 0.92 EUR per USD.")
```