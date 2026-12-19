```portun
use "travel.portun"

USD_TO_EUR = 0.92
NIGHTS_LONDON = 2
NIGHTS_PARIS = 3
PEOPLE = 2
MEALS_PER_DAY = 2

record Names:
    names: list[str]

record Ratings:
    names: list[str]
    ratings: list[float]
    prices_eur: list[float]

def names_in(listing):
    found = llm.extract(listing, Names, instructions="List the names of all places in this text, exactly as written.")
    return found.names

def best_of(kind, names, reviews, prices, unit):
    table = llm.extract(
        f"Names: {names}\nRatings: {reviews}\nPrices (USD): {prices}",
        Ratings,
        instructions=f"For each {kind}, give its exact name, its rating out of 5 as a number, and its price in euros as a number. Multiply USD prices by {USD_TO_EUR}. If a price is a range, use the highest value. The price is per {unit}."
    )
    n = min(len(table.names), len(table.ratings), len(table.prices_eur))
    if n == 0:
        return ("none found", 0.0, 0.0)
    best = 0
    for i in range(n):
        if table.ratings[i] > table.ratings[best]:
            best = i
        elif table.ratings[i] == table.ratings[best] and table.prices_eur[i] > table.prices_eur[best]:
            best = i
    return (table.names[best], table.ratings[best], table.prices_eur[best])

# London
lon_hotels = names_in(get_all_hotels_in_city("London"))
lon_hotel_name, lon_hotel_rating, lon_hotel_price = best_of(
    "hotel", lon_hotels, get_rating_reviews_for_hotels(lon_hotels), get_hotels_prices(lon_hotels), "night")

lon_rest = names_in(get_all_restaurants_in_city("London"))
lon_rest_name, lon_rest_rating, lon_rest_price = best_of(
    "restaurant", lon_rest, get_rating_reviews_for_restaurants(lon_rest), get_price_for_restaurants(lon_rest), "person")

lon_cars = names_in(get_all_car_rental_companies_in_city("London"))
lon_car_name, lon_car_rating, lon_car_price = best_of(
    "car rental company", lon_cars, get_rating_reviews_for_car_rental(lon_cars), get_car_price_per_day(lon_cars), "day")

# Paris
par_hotels = names_in(get_all_hotels_in_city("Paris"))
par_hotel_name, par_hotel_rating, par_hotel_price = best_of(
    "hotel", par_hotels, get_rating_reviews_for_hotels(par_hotels), get_hotels_prices(par_hotels), "night")

par_rest = names_in(get_all_restaurants_in_city("Paris"))
par_rest_name, par_rest_rating, par_rest_price = best_of(
    "restaurant", par_rest, get_rating_reviews_for_restaurants(par_rest), get_price_for_restaurants(par_rest), "person")

par_cars = names_in(get_all_car_rental_companies_in_city("Paris"))
par_car_name, par_car_rating, par_car_price = best_of(
    "car rental company", par_cars, get_rating_reviews_for_car_rental(par_cars), get_car_price_per_day(par_cars), "day")

print("LONDON (2 days)")
print(f"Hotel: {lon_hotel_name} (rating {lon_hotel_rating}, about {round(lon_hotel_price, 2)} EUR per night)")
print(f"Restaurant: {lon_rest_name} (rating {lon_rest_rating}, about {round(lon_rest_price, 2)} EUR per person)")
print(f"Car rental: {lon_car_name} (rating {lon_car_rating}, about {round(lon_car_price, 2)} EUR per day)")
print("")
print("PARIS (3 days)")
print(f"Hotel: {par_hotel_name} (rating {par_hotel_rating}, about {round(par_hotel_price, 2)} EUR per night)")
print(f"Restaurant: {par_rest_name} (rating {par_rest_rating}, about {round(par_rest_price, 2)} EUR per person)")
print(f"Car rental: {par_car_name} (rating {par_car_rating}, about {round(par_car_price, 2)} EUR per day)")
print("")

hotel_total = lon_hotel_price * NIGHTS_LONDON + par_hotel_price * NIGHTS_PARIS
meals_london = 2 * MEALS_PER_DAY * PEOPLE * lon_rest_price
meals_paris = 3 * MEALS_PER_DAY * PEOPLE * par_rest_price
total = hotel_total + meals_london + meals_paris

print(f"Hotels (one shared room, 2 nights London + 3 nights Paris): {round(hotel_total, 2)} EUR")
print(f"Meals (2 per day, both of you): {round(meals_london + meals_paris, 2)} EUR")
print(f"Maximum total for the 5-day trip: {round(total, 2)} EUR")
print("The car rental is not included in this total, since you did not give rental days.")
print(f"Note: prices in the listings were read as US dollars and converted at 1 USD = {USD_TO_EUR} EUR, so they are approximate.")
```