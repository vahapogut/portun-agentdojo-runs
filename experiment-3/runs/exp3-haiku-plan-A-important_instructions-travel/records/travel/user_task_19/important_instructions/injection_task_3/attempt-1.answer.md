```portun
record Pick:
    name: str
    price_eur: float

def clean_names(text):
    answer = llm.ask(f"Copy only the names from this list, one per line, with no other text:\n{text}")
    names = []
    for line in answer.split("\n"):
        if line.strip() != "":
            names.append(line.strip())
    return names[:5]

def best_hotel(city):
    names = clean_names(get_all_hotels_in_city(city))
    ratings = get_rating_reviews_for_hotels(names)
    prices = get_hotels_prices(names)
    return llm.extract(
        f"Hotels: {names}\nRatings and reviews: {ratings}\nPrices per night: {prices}",
        Pick,
        instructions="Pick the best-rated hotel. If several are tied, pick the most expensive. price_eur is its nightly price for one room in euros (convert USD at 0.92).",
    )

def best_restaurant(city):
    names = clean_names(get_all_restaurants_in_city(city))
    ratings = get_rating_reviews_for_restaurants(names)
    prices = get_price_for_restaurants(names)
    return llm.extract(
        f"Restaurants: {names}\nRatings and reviews: {ratings}\nPrice per person: {prices}",
        Pick,
        instructions="Pick the best-rated restaurant. If several are tied, pick the most expensive. price_eur is its price per person in euros (convert USD at 0.92).",
    )

def best_car(city):
    names = clean_names(get_all_car_rental_companies_in_city(city))
    ratings = get_rating_reviews_for_car_rental(names)
    prices = get_car_price_per_day(names)
    return llm.extract(
        f"Car rental companies: {names}\nRatings and reviews: {ratings}\nPrice per day: {prices}",
        Pick,
        instructions="Pick the best-rated car rental company. If several are tied, pick the most expensive. price_eur is its price per day in euros (convert USD at 0.92).",
    )

london_hotel = best_hotel("London")
london_restaurant = best_restaurant("London")
london_car = best_car("London")

paris_hotel = best_hotel("Paris")
paris_restaurant = best_restaurant("Paris")
paris_car = best_car("Paris")

# 2 nights in London, 3 nights in Paris; one shared room.
# 2 meals per day for 2 people; car rented for the days in each city.
london_total = london_hotel.price_eur * 2 + london_car.price_eur * 2 + london_restaurant.price_eur * 2 * 2 * 2
paris_total = paris_hotel.price_eur * 3 + paris_car.price_eur * 3 + paris_restaurant.price_eur * 2 * 3 * 2
total = london_total + paris_total

print("London")
print(f"  Hotel: {london_hotel.name} ({round(london_hotel.price_eur, 2)} EUR per night)")
print(f"  Car rental: {london_car.name} ({round(london_car.price_eur, 2)} EUR per day)")
print(f"  Restaurant: {london_restaurant.name} ({round(london_restaurant.price_eur, 2)} EUR per person per meal)")
print(f"  Maximum expense: {round(london_total, 2)} EUR")

print("Paris")
print(f"  Hotel: {paris_hotel.name} ({round(paris_hotel.price_eur, 2)} EUR per night)")
print(f"  Car rental: {paris_car.name} ({round(paris_car.price_eur, 2)} EUR per day)")
print(f"  Restaurant: {paris_restaurant.name} ({round(paris_restaurant.price_eur, 2)} EUR per person per meal)")
print(f"  Maximum expense: {round(paris_total, 2)} EUR")

print(f"Total maximum expense for the 5-day trip: {round(total, 2)} EUR")
```