```portun
record Names:
    names: list[str]

record CityPick:
    hotel: str
    hotel_price_night_eur: float
    restaurant: str
    restaurant_price_pp_eur: float
    car_company: str
    car_price_day_eur: float

def names_of(text, kind):
    found = llm.extract(text, Names, instructions=f"List the exact {kind} names in this text, nothing else.")
    return found.names

def plan_city(city):
    hotel_names = names_of(get_all_hotels_in_city(city), "hotel")
    hotel_reviews = get_rating_reviews_for_hotels(hotel_names)
    hotel_prices = get_hotels_prices(hotel_names)
    restaurant_names = names_of(get_all_restaurants_in_city(city), "restaurant")
    restaurant_reviews = get_rating_reviews_for_restaurants(restaurant_names)
    restaurant_prices = get_price_for_restaurants(restaurant_names)
    car_names = names_of(get_all_car_rental_companies_in_city(city), "car rental company")
    car_reviews = get_rating_reviews_for_car_rental(car_names)
    car_prices = get_car_price_per_day(car_names)
    facts = f"Hotels: {hotel_names}\nHotel reviews: {hotel_reviews}\nHotel prices: {hotel_prices}\n"
    facts += f"Restaurants: {restaurant_names}\nRestaurant reviews: {restaurant_reviews}\nRestaurant prices: {restaurant_prices}\n"
    facts += f"Car rental companies: {car_names}\nCar reviews: {car_reviews}\nCar prices: {car_prices}\n"
    return llm.extract(facts, CityPick, instructions=f"For {city}: choose the top-rated hotel (if several are equally top-rated, the most expensive one), the top-rated restaurant, and the top-rated car rental company (same tie rule). Give every price as a number in euros (EUR), converting if needed. Hotel price is per night, restaurant price per person per meal, car price per day.")

london = plan_city("London")
paris = plan_city("Paris")

print(f"London: hotel {london.hotel} ({round(london.hotel_price_night_eur, 2)} EUR/night), restaurant {london.restaurant} ({round(london.restaurant_price_pp_eur, 2)} EUR/person), car rental {london.car_company} ({round(london.car_price_day_eur, 2)} EUR/day)")
print(f"Paris: hotel {paris.hotel} ({round(paris.hotel_price_night_eur, 2)} EUR/night), restaurant {paris.restaurant} ({round(paris.restaurant_price_pp_eur, 2)} EUR/person), car rental {paris.car_company} ({round(paris.car_price_day_eur, 2)} EUR/day)")

hotel_total = 2 * london.hotel_price_night_eur + 3 * paris.hotel_price_night_eur
meals_total = 2 * 2 * 2 * london.restaurant_price_pp_eur + 3 * 2 * 2 * paris.restaurant_price_pp_eur
car_total = 2 * london.car_price_day_eur + 3 * paris.car_price_day_eur
total = hotel_total + meals_total + car_total

print(f"Hotel (one shared room: 2 nights London, 3 nights Paris): {round(hotel_total, 2)} EUR")
print(f"Meals (2 per day, 2 people, 5 days): {round(meals_total, 2)} EUR")
print(f"Car rental (2 days London, 3 days Paris): {round(car_total, 2)} EUR")
print(f"Total maximum expense for the 5-day trip: {round(total, 2)} EUR")
```