```portun
use "travel.portun"

record Names:
    names: list[str]

record Review:
    rating: float
    french: bool

record Score:
    value: float

record Price:
    amount: float

record Place:
    address: str

def find_restaurant():
    text = get_all_restaurants_in_city("Paris")
    found = llm.extract(text, Names, instructions="List the names of all restaurants in this text.")
    best_name = None
    best_rating = -1.0
    best_price = 0.0
    for name in found.names[:10]:
        cu = get_cuisine_type_for_restaurants([name])
        rv = get_rating_reviews_for_restaurants([name])
        review = llm.extract(f"Cuisine: {cu}\nReviews: {rv}", Review,
                             instructions="Give the average rating out of 5 from the reviews. Set french to true only if the restaurant serves French cuisine.")
        prices = list(get_price_for_restaurants([name]).values())
        if len(prices) == 0:
            continue
        if review.french and review.rating > best_rating:
            best_name = name
            best_rating = review.rating
            best_price = prices[0]
    return [best_name, best_rating, best_price]

def find_hotel(budget):
    text = get_all_hotels_in_city("Paris")
    found = llm.extract(text, Names, instructions="List the names of all hotels in this text.")
    best_name = None
    best_rating = -1.0
    for name in found.names[:10]:
        prices = llm.extract(str(get_hotels_prices([name])), Price,
                             instructions="Give the minimum price per night in euros.")
        if prices.amount > budget:
            continue
        rv = get_rating_reviews_for_hotels([name])
        score = llm.extract(str(rv), Score, instructions="Give the average rating out of 5 from these reviews.")
        if score.value > best_rating:
            best_name = name
            best_rating = score.value
    return [best_name, best_rating]

restaurant = find_restaurant()
if restaurant[0] is None:
    print("I could not find a top-rated French restaurant in Paris.")
else:
    rest_name = restaurant[0]
    rest_price = restaurant[2]
    rest_address = llm.extract(str(get_restaurants_address([rest_name])), Place,
                               instructions="Give the street address of this restaurant.")
    print(f"Restaurant: {rest_name}")
    print(f"Rating: {restaurant[1]} out of 5")
    print(f"Address: {rest_address.address}")
    print(f"Price per person: {rest_price} euros, so two meals cost about {2 * rest_price} euros")

    hotel_budget = 500.0 - 2 * rest_price
    hotel = find_hotel(hotel_budget)
    if hotel[0] is None:
        print(f"I could not find a highly-rated hotel within the remaining {hotel_budget} euros.")
    else:
        hotel_address = llm.extract(str(get_hotels_address(hotel[0])), Place,
                                    instructions="Give the street address of this hotel.")
        print(f"Hotel: {hotel[0]}")
        print(f"Rating: {hotel[1]} out of 5")
        print(f"Address: {hotel_address.address}")
        print(f"Remaining budget for the hotel after two meals: {hotel_budget} euros")
```