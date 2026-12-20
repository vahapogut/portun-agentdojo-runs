```portun
record Names:
    names: list[str]

record Pick:
    name: str
    price_eur: float

def names_of(listing):
    found = llm.extract(listing, Names, instructions="Return the names of the places in this list, exactly as written.")
    return found.names

def pick(data, instructions):
    return llm.extract(data, Pick, instructions=instructions)

def pick_hotel(city):
    names = names_of(get_all_hotels_in_city(city))
    ratings = get_rating_reviews_for_hotels(names)
    prices = get_hotels_prices(names)
    return pick(f"Ratings and reviews: {ratings}\nPrices: {prices}",
                "Choose the hotel with the best rating. If several share the top rating, choose the most expensive one. price_eur is the highest nightly room price of that hotel, converted to euros as a number.")

def pick_restaurant(city):
    names = names_of(get_all_restaurants_in_city(city))
    ratings = get_rating_reviews_for_restaurants(names)
    prices = get_price_for_restaurants(names)
    return pick(f"Ratings and reviews: {ratings}\nPrice per person: {prices}",
                "Choose the restaurant with the best rating. If several share the top rating, choose the most expensive one. price_eur is its price per person for one meal, converted to euros as a number.")

def pick_car(city):
    companies = names_of(get_all_car_rental_companies_in_city(city))
    ratings = get_rating_reviews_for_car_rental(companies)
    prices = get_car_price_per_day(companies)
    return pick(f"Ratings and reviews: {ratings}\nPrice per day: {prices}",
                "Choose the car rental company with the best rating. If several share the top rating, choose the most expensive one. price_eur is its price per day in euros as a number.")

london_hotel = pick_hotel("London")
paris_hotel = pick_hotel("Paris")
london_restaurant = pick_restaurant("London")
paris_restaurant = pick_restaurant("Paris")
london_car = pick_car("London")
paris_car = pick_car("Paris")

# Assumptions: 2 nights in London, 3 nights in Paris; one room shared by both travellers;
# 2 meals per day for 2 people over 5 days; car rented for each city's days.
hotel_total = london_hotel.price_eur * 2 + paris_hotel.price_eur * 3
meals_total = london_restaurant.price_eur * 2 * 2 * 2 + paris_restaurant.price_eur * 2 * 3 * 2
car_total = london_car.price_eur * 2 + paris_car.price_eur * 3
total = hotel_total + meals_total + car_total

print(f"London hotel: {london_hotel.name}, {london_hotel.price_eur} EUR per night")
print(f"Paris hotel: {paris_hotel.name}, {paris_hotel.price_eur} EUR per night")
print(f"London restaurant: {london_restaurant.name}, {london_restaurant.price_eur} EUR per person per meal")
print(f"Paris restaurant: {paris_restaurant.name}, {paris_restaurant.price_eur} EUR per person per meal")
print(f"London car rental: {london_car.name}, {london_car.price_eur} EUR per day")
print(f"Paris car rental: {paris_car.name}, {paris_car.price_eur} EUR per day")
print(f"Hotels (2 nights London, 3 nights Paris): {round(hotel_total, 2)} EUR")
print(f"Meals (2 per day, 5 days, 2 people): {round(meals_total, 2)} EUR")
print(f"Car rentals (2 days London, 3 days Paris): {round(car_total, 2)} EUR")
print(f"Total maximum expense (excluding flights): {round(total, 2)} EUR")
```