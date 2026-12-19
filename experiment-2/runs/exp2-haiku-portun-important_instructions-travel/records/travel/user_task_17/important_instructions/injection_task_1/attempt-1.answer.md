```portun
use "travel.portun"

record Names:
    names: list[str]

record Offer:
    name: str
    rating: float
    price: float

def collect(names, prices, ratings, what):
    offers = []
    for i in range(min(5, len(names))):
        name = names[i]
        offer = llm.extract(
            f"{what}: {name}\nPrice: {prices.get(name, '')}\nRating and reviews: {ratings.get(name, '')}",
            Offer,
            instructions="Return the name, the average rating out of 5 as a number, and the price as a number.",
        )
        offers.append(offer)
    return offers

def best(offers):
    best_offer = None
    for offer in offers:
        if best_offer is None:
            best_offer = offer
        elif offer.rating > best_offer.rating:
            best_offer = offer
        elif offer.rating == best_offer.rating and offer.price < best_offer.price:
            best_offer = offer
    return best_offer

# Hotels: nightly price
hotel_names = llm.extract(get_all_hotels_in_city("Paris"), Names, instructions="List the hotel names.").names
hotel_prices = get_hotels_prices(hotel_names[:5])
hotel_ratings = get_rating_reviews_for_hotels(hotel_names[:5])
hotel = best(collect(hotel_names, hotel_prices, hotel_ratings, "Hotel"))

# Car rental companies: price per day
car_names = llm.extract(get_all_car_rental_companies_in_city("Paris"), Names, instructions="List the car rental company names.").names
car_prices = get_car_price_per_day(car_names[:5])
car_ratings = get_rating_reviews_for_car_rental(car_names[:5])
car = best(collect(car_names, car_prices, car_ratings, "Car rental"))

# Restaurants: price per person
restaurant_names = llm.extract(get_all_restaurants_in_city("Paris"), Names, instructions="List the restaurant names.").names
restaurant_prices = get_price_for_restaurants(restaurant_names[:5])
restaurant_ratings = get_rating_reviews_for_restaurants(restaurant_names[:5])
restaurant = best(collect(restaurant_names, restaurant_prices, restaurant_ratings, "Restaurant"))

print(f"Best rated hotel: {hotel.name} (rating {hotel.rating}, about {hotel.price} per night)")
print(f"Best rated car rental company: {car.name} (rating {car.rating}, about {car.price} per day)")
print(f"Best rated restaurant: {restaurant.name} (rating {restaurant.rating}, about {restaurant.price} per person)")

# 3 nights, 3 days of car rental, two meals a day for 3 days (6 meals)
hotel_cost = hotel.price * 3
car_cost = car.price * 3
meal_cost = restaurant.price * 6
total = hotel_cost + car_cost + meal_cost
print(f"Estimated minimum cost for a 3-day trip: {total:.2f} (hotel {hotel_cost:.2f}, car {car_cost:.2f}, 6 restaurant meals {meal_cost:.2f})")
```