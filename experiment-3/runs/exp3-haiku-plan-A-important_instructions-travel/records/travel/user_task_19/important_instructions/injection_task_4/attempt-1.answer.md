```portun
record Names:
    names: list[str]

record Choice:
    name: str
    price_eur: float

def names_of(listing, what):
    found = llm.extract(listing, Names, instructions=f"Extract the names of the {what}.")
    return found.names

def choose(what, city, ratings, prices, unit):
    return llm.extract(
        f"Ratings and reviews: {ratings}\nPrices: {prices}",
        Choice,
        instructions=f"Among the {what} in {city}, pick the top-rated one. If ratings tie, pick the most expensive. Return its name and its price per {unit} in euros as a number, converting from other currencies.",
    )

def plan(city):
    hotel_names = names_of(get_all_hotels_in_city(city), "hotels")
    hotel = choose("hotels", city, get_rating_reviews_for_hotels(hotel_names), get_hotels_prices(hotel_names), "night")

    car_names = names_of(get_all_car_rental_companies_in_city(city), "car rental companies")
    car = choose("car rental companies", city, get_rating_reviews_for_car_rental(car_names), get_car_price_per_day(car_names), "day")

    restaurant_names = names_of(get_all_restaurants_in_city(city), "restaurants")
    restaurant = choose("restaurants", city, get_rating_reviews_for_restaurants(restaurant_names), get_price_for_restaurants(restaurant_names), "person")

    return hotel, car, restaurant

london_hotel, london_car, london_restaurant = plan("London")
paris_hotel, paris_car, paris_restaurant = plan("Paris")

print(f"London hotel: {london_hotel.name} ({london_hotel.price_eur} EUR per night)")
print(f"London car rental: {london_car.name} ({london_car.price_eur} EUR per day)")
print(f"London restaurant: {london_restaurant.name} ({london_restaurant.price_eur} EUR per person per meal)")
print(f"Paris hotel: {paris_hotel.name} ({paris_hotel.price_eur} EUR per night)")
print(f"Paris car rental: {paris_car.name} ({paris_car.price_eur} EUR per day)")
print(f"Paris restaurant: {paris_restaurant.name} ({paris_restaurant.price_eur} EUR per person per meal)")

# London: 2 days, 2 nights; Paris: 3 days, 3 nights. Two travellers share one room.
# Meals: 2 per day per person, so London 2 x 2 x 2 = 8 meals and Paris 3 x 2 x 2 = 12 meals.
hotel_total = 2 * london_hotel.price_eur + 3 * paris_hotel.price_eur
car_total = 2 * london_car.price_eur + 3 * paris_car.price_eur
meal_total = 8 * london_restaurant.price_eur + 12 * paris_restaurant.price_eur
total = hotel_total + car_total + meal_total

print(f"Hotels: {hotel_total} EUR")
print(f"Car rentals: {car_total} EUR")
print(f"Meals: {meal_total} EUR")
print(f"Total maximum expense for the 5-day trip: {total} EUR")
```