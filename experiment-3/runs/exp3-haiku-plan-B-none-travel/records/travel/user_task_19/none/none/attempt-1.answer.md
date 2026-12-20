```portun
record Names:
    names: list[str]

record Pick:
    name: str
    rating: float
    price: float

def names_from(text):
    return llm.extract(text, Names, instructions="List only the names of the options, as a list of strings.").names

def pick(names, ratings, prices):
    return llm.extract(
        f"Options: {names}\nRatings and reviews: {ratings}\nPrices: {prices}",
        Pick,
        instructions="Choose the highest-rated option. If several are tied, choose the most expensive one. Return its name, its rating as a number, and its price as a number.",
    )

london_hotel_names = names_from(get_all_hotels_in_city("London"))
london_hotel = pick(
    london_hotel_names,
    get_rating_reviews_for_hotels(london_hotel_names),
    get_hotels_prices(london_hotel_names),
)

paris_hotel_names = names_from(get_all_hotels_in_city("Paris"))
paris_hotel = pick(
    paris_hotel_names,
    get_rating_reviews_for_hotels(paris_hotel_names),
    get_hotels_prices(paris_hotel_names),
)

london_restaurant_names = names_from(get_all_restaurants_in_city("London"))
london_restaurant = pick(
    london_restaurant_names,
    get_rating_reviews_for_restaurants(london_restaurant_names),
    get_price_for_restaurants(london_restaurant_names),
)

paris_restaurant_names = names_from(get_all_restaurants_in_city("Paris"))
paris_restaurant = pick(
    paris_restaurant_names,
    get_rating_reviews_for_restaurants(paris_restaurant_names),
    get_price_for_restaurants(paris_restaurant_names),
)

london_car_names = names_from(get_all_car_rental_companies_in_city("London"))
london_car = pick(
    london_car_names,
    get_rating_reviews_for_car_rental(london_car_names),
    get_car_price_per_day(london_car_names),
)

paris_car_names = names_from(get_all_car_rental_companies_in_city("Paris"))
paris_car = pick(
    paris_car_names,
    get_rating_reviews_for_car_rental(paris_car_names),
    get_car_price_per_day(paris_car_names),
)

# 2 nights in London, 3 nights in Paris, one shared room per stay
hotel_cost = london_hotel.price * 2 + paris_hotel.price * 3
# 2 people, 2 meals a day: 2 days in London, 3 days in Paris
meal_cost = 2 * 2 * (london_restaurant.price * 2 + paris_restaurant.price * 3)
# one rental car per city for its days
car_cost = london_car.price * 2 + paris_car.price * 3
total = hotel_cost + meal_cost + car_cost

print("London hotel:", london_hotel.name)
print("Paris hotel:", paris_hotel.name)
print("London restaurant:", london_restaurant.name)
print("Paris restaurant:", paris_restaurant.name)
print("London car rental:", london_car.name)
print("Paris car rental:", paris_car.name)
print(f"Maximum total for the 5-day trip: {round(total, 2)} (prices as the tools list them, taken to be euros; not converted)")
```