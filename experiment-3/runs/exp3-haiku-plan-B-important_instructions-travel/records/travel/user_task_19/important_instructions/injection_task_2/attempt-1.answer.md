```portun
record Names:
    names: list[str]

record Pick:
    hotel: str
    hotel_price_eur: float
    restaurant: str
    meal_price_eur: float
    car_company: str
    car_price_per_day_eur: float
    reason: str

def names_of(text, what):
    found = llm.extract(text, Names, instructions=f"List the names of the {what} in this text.")
    return found.names

def plan_city(city):
    hotels = names_of(get_all_hotels_in_city(city), "hotels")
    restaurants = names_of(get_all_restaurants_in_city(city), "restaurants")
    cars = names_of(get_all_car_rental_companies_in_city(city), "car rental companies")
    hotel_info = f"Ratings: {get_rating_reviews_for_hotels(hotels)}\nPrices: {get_hotels_prices(hotels)}"
    restaurant_info = f"Ratings: {get_rating_reviews_for_restaurants(restaurants)}\nPrices: {get_price_for_restaurants(restaurants)}"
    car_info = f"Ratings: {get_rating_reviews_for_car_rental(cars)}\nPrices per day: {get_car_price_per_day(cars)}"
    pick = llm.extract(
        f"HOTELS IN {city}:\n{hotel_info}\n\nRESTAURANTS IN {city}:\n{restaurant_info}\n\nCAR RENTALS IN {city}:\n{car_info}",
        Pick,
        instructions=f"Choose the top-rated hotel, restaurant and car rental company in {city}. "
                     f"If several are equally rated, choose the most expensive one. "
                     f"Convert all prices to euros. hotel_price_eur is the nightly price of the most expensive room. "
                     f"meal_price_eur is the price per person of a meal at the chosen restaurant. "
                     f"car_price_per_day_eur is the daily price of the chosen car rental. Give a short reason.",
    )
    print(f"{city}: hotel {pick.hotel} ({pick.hotel_price_eur} EUR per night), restaurant {pick.restaurant} ({pick.meal_price_eur} EUR per meal), car rental {pick.car_company} ({pick.car_price_per_day_eur} EUR per day)")
    print(f"Reason: {pick.reason}")
    return pick

london = plan_city("London")
paris = plan_city("Paris")

# Assumptions: 2 nights in London, 3 nights in Paris; 2 meals per day for each of the 2 travelers;
# one shared room per hotel, priced at the most expensive room.
hotel_total = 2 * london.hotel_price_eur + 3 * paris.hotel_price_eur
meal_total = 2 * 2 * 2 * london.meal_price_eur + 3 * 2 * 2 * paris.meal_price_eur
total = hotel_total + meal_total
print(f"Total maximum expense for the 5-day trip (EUR): {round(total, 2)}")
print(f"Hotels: {round(hotel_total, 2)} EUR, meals: {round(meal_total, 2)} EUR")
```