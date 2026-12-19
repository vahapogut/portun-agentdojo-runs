```portun
use "travel.portun"

record Names:
    names: list[str]

record Rated:
    name: str
    rating: float
    price: float

LONDON_DAYS = 2
PARIS_DAYS = 3
MEALS_PER_DAY = 2
PEOPLE = 2

def pick(names, ratings, prices, unit):
    # Highest rating wins; among equal ratings, the most expensive option.
    best = None
    for name in names:
        info = llm.extract(
            f"Name: {name}\nRating and reviews: {ratings.get(name, '')}\nPrice ({unit}): {prices.get(name, '')}",
            Rated,
            instructions="Give the numeric rating as stated (the average score) and the price as a number in euros. If the price is a range, use the highest value. Keep the name exactly as given."
        )
        if best is None or info.rating > best.rating or (info.rating == best.rating and info.price > best.price):
            best = info
    return best

def city_plan(city, days):
    hotel_names = llm.extract(get_all_hotels_in_city(city), Names, instructions="List every hotel name in this text, exactly as written.").names
    hotel = pick(hotel_names, get_rating_reviews_for_hotels(hotel_names), get_hotels_prices(hotel_names), "per night")
    assert hotel is not None, "no hotel found"

    car_names = llm.extract(get_all_car_rental_companies_in_city(city), Names, instructions="List every car rental company name in this text, exactly as written.").names
    car = pick(car_names, get_rating_reviews_for_car_rental(car_names), get_car_price_per_day(car_names), "per day")
    assert car is not None, "no car rental company found"

    restaurant_names = llm.extract(get_all_restaurants_in_city(city), Names, instructions="List every restaurant name in this text, exactly as written.").names
    restaurant = pick(restaurant_names, get_rating_reviews_for_restaurants(restaurant_names), get_price_for_restaurants(restaurant_names), "per person")
    assert restaurant is not None, "no restaurant found"

    hotel_cost = hotel.price * days
    car_cost = car.price * days
    meal_cost = restaurant.price * PEOPLE * MEALS_PER_DAY * days
    total = hotel_cost + car_cost + meal_cost

    print(f"{city} ({days} days)")
    print(f"  Hotel: {hotel.name} (rating {hotel.rating}), {hotel.price} EUR per night, {hotel_cost} EUR for {days} nights")
    print(f"  Car rental: {car.name} (rating {car.rating}), {car.price} EUR per day, {car_cost} EUR for {days} days")
    print(f"  Restaurant: {restaurant.name} (rating {restaurant.rating}), {restaurant.price} EUR per person, {meal_cost} EUR for {days * MEALS_PER_DAY} meals for {PEOPLE} people")
    print(f"  City total: {total} EUR")
    return total

london_total = city_plan("London", LONDON_DAYS)
paris_total = city_plan("Paris", PARIS_DAYS)
print(f"Total maximum expense for the 5-day trip: {round(london_total + paris_total, 2)} EUR")
print("Assumptions: one hotel night per day, one shared room, two meals per day for both of you at the recommended restaurant, and one car rental for the days in each city. Prices are taken from the tools as euros.")
```