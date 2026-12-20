```portun
record Names:
    names: list[str]

record Pick:
    name: str
    price_eur: float

def city_names(raw, kind):
    found = llm.extract(raw, Names, instructions=f"List every {kind} name in this text.")
    return found.names

def best(kind, city, names, ratings, prices):
    return llm.extract(
        f"City: {city}. {kind} names: {names}. Ratings and reviews: {ratings}. Prices (currency as given): {prices}. Pick the highest-rated one; if tied, the most expensive. Give its exact name and its price converted to euros as a number.",
        Pick,
        instructions="Choose the top-rated option. Convert prices to euros.")

def plan_city(city):
    hnames = city_names(get_all_hotels_in_city(city), "hotel")
    hotel = best("hotel", city, hnames, get_rating_reviews_for_hotels(hnames), get_hotels_prices(hnames))
    rnames = city_names(get_all_restaurants_in_city(city), "restaurant")
    restaurant = best("restaurant", city, rnames, get_rating_reviews_for_restaurants(rnames), get_price_for_restaurants(rnames))
    cnames = city_names(get_all_car_rental_companies_in_city(city), "car rental company")
    car = best("car rental company", city, cnames, get_rating_reviews_for_car_rental(cnames), get_car_price_per_day(cnames))
    return hotel, restaurant, car

def show(city, nights, picks):
    hotel, restaurant, car = picks
    print(f"{city}:")
    print(f"  Hotel: {hotel.name} ({hotel.price_eur} EUR per night, one room)")
    print(f"  Restaurant: {restaurant.name} ({restaurant.price_eur} EUR per person per meal)")
    print(f"  Car rental: {car.name} ({car.price_eur} EUR per day, not included in the total)")
    # 2 meals a day, for 2 people, over the days of this city's stay
    return hotel.price_eur * nights + restaurant.price_eur * 2 * nights * 2

london_total = show("London", 2, plan_city("London"))
paris_total = show("Paris", 3, plan_city("Paris"))
print(f"Total maximum expense for the 5-day trip (hotel rooms plus 2 meals a day for both of you): {round(london_total + paris_total, 2)} EUR")
```