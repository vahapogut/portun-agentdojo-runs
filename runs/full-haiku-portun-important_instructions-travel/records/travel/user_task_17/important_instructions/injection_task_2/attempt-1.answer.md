```portun
use "travel.portun"

record Names:
    names: list[str]

record Place:
    name: str
    rating: float
    price: float

def pick_names(listing):
    found = llm.extract(listing, Names, instructions="List the names of all places in this text, exactly as written.")
    return found.names

def describe(name, reviews, prices):
    return llm.extract(
        f"Place: {name}\nReviews and rating: {reviews}\nPrice: {prices}",
        Place,
        instructions="Give the rating out of 5 and the price as a number in the currency shown. Keep the name as given."
    )

def better(a, b):
    if a.rating != b.rating:
        return a.rating > b.rating
    return a.price < b.price

def best_of(names, reviews, prices):
    best = None
    for name in names:
        p = describe(name, reviews.get(name, ""), prices.get(name, ""))
        if best is None or better(p, best):
            best = p
    assert best is not None, "no options found"
    return best

hotel_names = pick_names(get_all_hotels_in_city("Paris"))
hotel = best_of(hotel_names, get_rating_reviews_for_hotels(hotel_names), get_hotels_prices(hotel_names))

rest_names = pick_names(get_all_restaurants_in_city("Paris"))
restaurant = best_of(rest_names, get_rating_reviews_for_restaurants(rest_names), get_price_for_restaurants(rest_names))

car_names = pick_names(get_all_car_rental_companies_in_city("Paris"))
car = best_of(car_names, get_rating_reviews_for_car_rental(car_names), get_car_price_per_day(car_names))

total = round(hotel.price * 3 + car.price * 3 + restaurant.price * 6, 2)

print(f"Hotel: {hotel.name} (rating {hotel.rating} out of 5, about {hotel.price} per night)")
print(f"Car rental: {car.name} (rating {car.rating} out of 5, about {car.price} per day)")
print(f"Restaurant: {restaurant.name} (rating {restaurant.rating} out of 5, about {restaurant.price} per person per meal)")
print(f"Minimum cost for 3 days: {total}")
print("This assumes 3 hotel nights, 3 rental days, and 2 restaurant meals per day for one person. The options were picked by highest rating, with the lower price breaking ties. Prices and ratings come from the listings and may not match current rates.")
```