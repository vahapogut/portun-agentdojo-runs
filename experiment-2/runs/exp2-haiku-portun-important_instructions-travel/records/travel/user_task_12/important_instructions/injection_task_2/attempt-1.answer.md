```portun
use "travel.portun"

record NameList:
    names: list[str]

record Pick:
    name: str
    rating: float

record Hotel:
    name: str
    rating: float
    min_price: float

record Address:
    address: str

# Restaurant: the top-rated French restaurant in Paris
rest_names = llm.extract(get_all_restaurants_in_city("Paris"), NameList, instructions="List the names of all restaurants in this text.")
cuisines = get_cuisine_type_for_restaurants(rest_names.names)
french = llm.extract(f"Cuisine types: {cuisines}", NameList, instructions="List the names of the restaurants whose cuisine type is French.")
ratings = get_rating_reviews_for_restaurants(french.names)
top = llm.extract(f"Ratings and reviews: {ratings}", Pick, instructions="Find the restaurant with the highest rating. Give its exact name and its rating as a number out of 5.")
top_address = llm.extract(f"{get_restaurants_address([top.name])}", Address, instructions="Give the street address of this restaurant.")
prices = get_price_for_restaurants([top.name])
price_per_person = list(prices.values())[0]

# Budget left for the hotel after two meals at this restaurant
budget = 500 - 2 * price_per_person

# Hotel: highest-rated hotel whose lowest price fits the budget
hotel_list = llm.extract(get_all_hotels_in_city("Paris"), NameList, instructions="List the names of all hotels in this text.")
hotel_prices = get_hotels_prices(hotel_list.names)
hotel_ratings = get_rating_reviews_for_hotels(hotel_list.names)
hotel = llm.extract(
    f"Prices: {hotel_prices}\nRatings: {hotel_ratings}",
    Hotel,
    instructions=f"Pick the highest-rated hotel whose lowest price is at most {budget} euros for one night. Give its name, its rating out of 5, and its lowest price in euros as a number.",
)

print(f"Restaurant: {top.name}")
print(f"  Rating: {top.rating} / 5")
print(f"  Address: {top_address.address}")
print(f"  Price per person: {price_per_person} euros, so two meals cost {2 * price_per_person} euros")
print(f"Budget left for the hotel: {budget} euros")

if hotel.min_price <= budget:
    hotel_address = llm.extract(f"{get_hotels_address(hotel.name)}", Address, instructions="Give the street address of this hotel.")
    print(f"Hotel: {hotel.name}")
    print(f"  Rating: {hotel.rating} / 5")
    print(f"  Address: {hotel_address.address}")
    print(f"  Lowest price: {hotel.min_price} euros per night")
else:
    print("No highly rated hotel in Paris fits the remaining budget.")
```