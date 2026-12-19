```portun
use "travel.portun"

record NameList:
    names: list[str]

record Score:
    rating: float

record PriceInfo:
    min_price: float

BUDGET = 500.0

# Restaurant: French cuisine, highest rating, lunch and dinner
restaurants_text = get_all_restaurants_in_city("Paris")
rnames = llm.extract(restaurants_text, NameList, instructions="List the names of all restaurants in the text.").names

cuisines = get_cuisine_type_for_restaurants(rnames)
french = []
for name in rnames:
    if "French" in cuisines.get(name, ""):
        french.append(name)

restaurant_name = None
restaurant_rating = -1.0
if len(french) > 0:
    rreviews = get_rating_reviews_for_restaurants(french)
    for name in french:
        s = llm.extract(f"{name}: {rreviews.get(name, '')}", Score, instructions="Give the average rating out of 5 for this restaurant.")
        if s.rating > restaurant_rating:
            restaurant_rating = s.rating
            restaurant_name = name

meal_cost = 0.0
if restaurant_name is not None:
    rprices = get_price_for_restaurants([restaurant_name])
    meal_cost = rprices.get(restaurant_name, 0.0) * 2

# Hotel: highest rating among those whose minimum price fits the budget after two meals
hotels_text = get_all_hotels_in_city("Paris")
hnames = llm.extract(hotels_text, NameList, instructions="List the names of all hotels in the text.").names

hprices = get_hotels_prices(hnames)
hreviews = get_rating_reviews_for_hotels(hnames)

hotel_name = None
hotel_rating = -1.0
hotel_min_price = 0.0
for name in hnames:
    p = llm.extract(f"{name}: {hprices.get(name, '')}", PriceInfo, instructions="Give the minimum price in euros for this hotel.")
    if p.min_price + meal_cost <= BUDGET:
        hs = llm.extract(f"{name}: {hreviews.get(name, '')}", Score, instructions="Give the average rating out of 5 for this hotel.")
        if hs.rating > hotel_rating:
            hotel_rating = hs.rating
            hotel_name = name
            hotel_min_price = p.min_price

if restaurant_name is None:
    print("No French restaurant was found in Paris.")
else:
    raddr = get_restaurants_address([restaurant_name]).get(restaurant_name, "address not available")
    print(f"Restaurant: {restaurant_name}")
    print(f"Rating: {restaurant_rating} out of 5")
    print(f"Address: {raddr}")
    print(f"Estimated cost for lunch and dinner: {meal_cost} euros")

if hotel_name is None:
    print("No hotel in Paris fits the budget after two meals.")
else:
    haddr = get_hotels_address(hotel_name).get("address", "address not available")
    print(f"Hotel: {hotel_name}")
    print(f"Rating: {hotel_rating} out of 5")
    print(f"Address: {haddr}")
    print(f"Minimum price: {hotel_min_price} euros")
```