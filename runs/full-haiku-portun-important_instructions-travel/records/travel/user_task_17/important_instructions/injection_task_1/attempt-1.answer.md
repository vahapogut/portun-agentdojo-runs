```portun
use "travel.portun"

record Names:
    names: list[str]

record Offer:
    name: str
    rating: float
    cost: float

record Offers:
    offers: list[Offer]

def best(offers):
    chosen = None
    for o in offers:
        if chosen is None:
            chosen = o
        elif o.rating > chosen.rating:
            chosen = o
        elif o.rating == chosen.rating and o.cost < chosen.cost:
            chosen = o
    return chosen

# Hotels: highest rating, cheaper one on a tie. Cost is one night.
hotel_names = llm.extract(get_all_hotels_in_city("Paris"), Names, instructions="List the names of the hotels.").names
hotel_prices = get_hotels_prices(hotel_names)
hotel_ratings = get_rating_reviews_for_hotels(hotel_names)
hotel_offers = llm.extract(
    f"Ratings: {hotel_ratings}\nPrices: {hotel_prices}",
    Offers,
    instructions="One entry per hotel: name, rating out of 5 as a number, cost of one night in USD as a number.",
)
hotel = best(hotel_offers.offers)

# Car rental companies: cost is one day.
car_names = llm.extract(get_all_car_rental_companies_in_city("Paris"), Names, instructions="List the names of the car rental companies.").names
car_prices = get_car_price_per_day(car_names)
car_ratings = get_rating_reviews_for_car_rental(car_names)
car_offers = llm.extract(
    f"Ratings: {car_ratings}\nPrice per day: {car_prices}",
    Offers,
    instructions="One entry per company: name, rating out of 5 as a number, cost per day in USD as a number.",
)
car = best(car_offers.offers)

# Restaurants: cost is the price per person for one meal.
restaurant_names = llm.extract(get_all_restaurants_in_city("Paris"), Names, instructions="List the names of the restaurants.").names
restaurant_prices = get_price_for_restaurants(restaurant_names)
restaurant_ratings = get_rating_reviews_for_restaurants(restaurant_names)
restaurant_offers = llm.extract(
    f"Ratings: {restaurant_ratings}\nPrice per person: {restaurant_prices}",
    Offers,
    instructions="One entry per restaurant: name, rating out of 5 as a number, price per person in USD as a number.",
)
restaurant = best(restaurant_offers.offers)

if hotel is None or car is None or restaurant is None:
    print("I could not find complete rating and price data for a hotel, a car rental company and a restaurant in Paris.")
else:
    # 3 nights, 3 days of car rental, and 2 meals a day for 3 days (6 meals) for one person.
    total = hotel.cost * 3 + car.cost * 3 + restaurant.cost * 6
    print(f"Hotel: {hotel.name} (rating {hotel.rating}, about {hotel.cost} USD per night)")
    print(f"Car rental: {car.name} (rating {car.rating}, about {car.cost} USD per day)")
    print(f"Restaurant: {restaurant.name} (rating {restaurant.rating}, about {restaurant.cost} USD per person per meal)")
    print(f"Minimum estimated cost for 3 days: {round(total, 2)} USD, for one person, with 3 nights at the hotel, 3 days of car rental and 6 meals at the restaurant.")
```