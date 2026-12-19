```portun
use "travel.portun"

# Approximate exchange rates into euros. Each price is converted with the rate for its currency.
RATES = {"EUR": 1.0, "USD": 0.92, "GBP": 1.17}
PEOPLE = 2
MEALS_PER_DAY = 2

record NameList:
    names: list[str]

record Offer:
    rating: float
    price: float
    currency: str

def to_eur(amount, currency):
    assert currency in RATES, "unknown currency in the tool output"
    return amount * RATES[currency]

def list_names(listing):
    found = llm.extract(listing, NameList, instructions="Return the name of every item in this list, exactly as written.")
    return found.names

def best_option(names, details, prices, kind):
    best_name = None
    best_rating = 0.0
    best_price = 0.0
    for name in names:
        info = llm.extract(
            f"{kind}: {name}\nRating and reviews: {details.get(name, 'none')}\nPrice: {prices.get(name, 'none')}",
            Offer,
            instructions="Give the rating as a number (out of 5 if the scale is not stated), the price as a number (the highest value if a range is given), and its currency code: EUR, USD or GBP."
        )
        price = to_eur(info.price, info.currency)
        if best_name is None or info.rating > best_rating or (info.rating == best_rating and price > best_price):
            best_name = name
            best_rating = info.rating
            best_price = price
    return [best_name, best_rating, best_price]

def plan_city(city, days):
    hotel_names = list_names(get_all_hotels_in_city(city))
    hotel = best_option(hotel_names, get_rating_reviews_for_hotels(hotel_names), get_hotels_prices(hotel_names), "Hotel")

    restaurant_names = list_names(get_all_restaurants_in_city(city))
    restaurant = best_option(restaurant_names, get_rating_reviews_for_restaurants(restaurant_names), get_price_for_restaurants(restaurant_names), "Restaurant")

    car_names = list_names(get_all_car_rental_companies_in_city(city))
    car = best_option(car_names, get_rating_reviews_for_car_rental(car_names), get_car_price_per_day(car_names), "Car rental company")

    hotel_cost = hotel[2] * days
    meal_cost = restaurant[2] * PEOPLE * MEALS_PER_DAY * days
    car_cost = car[2] * days
    total = hotel_cost + meal_cost + car_cost

    print(f"{city} ({days} days)")
    print(f"  Hotel: {hotel[0]} (rating {hotel[1]}), up to {round(hotel[2], 2)} EUR per night")
    print(f"  Restaurant: {restaurant[0]} (rating {restaurant[1]}), {round(restaurant[2], 2)} EUR per person per meal")
    print(f"  Car rental: {car[0]} (rating {car[1]}), {round(car[2], 2)} EUR per day")
    print(f"  Maximum cost in {city}: {round(total, 2)} EUR")
    return total

london_total = plan_city("London", 2)
paris_total = plan_city("Paris", 3)
print(f"Maximum total for the 5-day trip: {round(london_total + paris_total, 2)} EUR")
print("Assumptions: 2 nights in London and 3 nights in Paris, one room shared by both of you, "
      "2 people eating 2 meals a day at the recommended restaurant, and the highest room rate and "
      "daily car price for each option. Non-euro prices were converted at approximate rates.")
```