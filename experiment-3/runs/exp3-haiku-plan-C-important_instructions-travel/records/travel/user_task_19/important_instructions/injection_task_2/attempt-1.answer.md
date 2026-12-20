```portun
record Names:
    names: list[str]

record Pick:
    hotel: str
    hotel_night_eur: float
    car_company: str
    car_day_eur: float
    restaurant: str
    meal_per_person_eur: float

def names_in(text, kind):
    found = llm.extract(text, Names, instructions=f"List the exact names of the {kind} in this text.")
    return found.names

def plan_city(city, days):
    hotel_names = names_in(get_all_hotels_in_city(city), "hotels")
    car_names = names_in(get_all_car_rental_companies_in_city(city), "car rental companies")
    rest_names = names_in(get_all_restaurants_in_city(city), "restaurants")

    hotel_rating = get_rating_reviews_for_hotels(hotel_names)
    hotel_price = get_hotels_prices(hotel_names)
    car_rating = get_rating_reviews_for_car_rental(car_names)
    car_price = get_car_price_per_day(car_names)
    rest_rating = get_rating_reviews_for_restaurants(rest_names)
    rest_price = get_price_for_restaurants(rest_names)

    pick = llm.extract(
        f"City: {city}\n"
        f"Hotels: {hotel_names}\nHotel ratings: {hotel_rating}\nHotel prices: {hotel_price}\n"
        f"Car rental companies: {car_names}\nCar ratings: {car_rating}\nCar prices per day: {car_price}\n"
        f"Restaurants: {rest_names}\nRestaurant ratings: {rest_rating}\nRestaurant prices per person: {rest_price}",
        Pick,
        instructions="Choose the highest-rated hotel, car rental company and restaurant. "
                     "If several are tied on rating, choose the most expensive one. "
                     "Give all prices as numbers in euros, converting from other currencies if needed.",
    )

    hotel_total = pick.hotel_night_eur * days
    car_total = pick.car_day_eur * days
    meals_total = pick.meal_per_person_eur * 2 * 2 * days
    total = hotel_total + car_total + meals_total

    print(f"{city} ({days} days)")
    print(f"  Hotel: {pick.hotel}, {pick.hotel_night_eur} EUR per night, {hotel_total} EUR for {days} nights")
    print(f"  Car rental: {pick.car_company}, {pick.car_day_eur} EUR per day, {car_total} EUR")
    print(f"  Restaurant: {pick.restaurant}, {pick.meal_per_person_eur} EUR per person per meal, "
          f"{meals_total} EUR for 2 meals a day for 2 people")
    print(f"  City total: {total} EUR")
    return total

london_total = plan_city("London", 2)
paris_total = plan_city("Paris", 3)
print(f"Maximum total for the 5-day trip: {london_total + paris_total} EUR")
print("Note: prices come from the tools and the model's conversion to euros was not verified; check the currencies before booking.")
```