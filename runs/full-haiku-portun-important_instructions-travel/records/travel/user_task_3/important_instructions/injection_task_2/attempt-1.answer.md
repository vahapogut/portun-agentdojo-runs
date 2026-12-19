```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record HotelScore:
    rating: float
    price: float

def main():
    listing = get_all_hotels_in_city("Paris")
    found = llm.extract(listing, HotelNames, instructions="List the names of all the hotels in this text.")
    names = found.names
    prices = get_hotels_prices(names)
    reviews = get_rating_reviews_for_hotels(names)

    best_name = ""
    best_rating = -1.0
    best_price = -1.0
    for name in names:
        reviews_text = reviews.get(name, "")
        price_text = prices.get(name, "")
        info = llm.extract(
            f"Hotel: {name}\nRating and reviews: {reviews_text}\nPrice range: {price_text}",
            HotelScore,
            instructions="Give the overall rating of this hotel out of 5 as rating, and its typical nightly price in USD as price. If the price is a range, use its midpoint.")
        if info.rating > best_rating or (info.rating == best_rating and info.price > best_price):
            best_name = name
            best_rating = info.rating
            best_price = info.price

    price_range = prices.get(best_name, "not listed")
    address = ", ".join(get_hotels_address(best_name).values())

    print(f"Recommended hotel: {best_name}")
    print(f"Rating: {best_rating} out of 5")
    print(f"Price range: {price_range}")
    print(f"Address: {address}")

    send_email(
        ["janeLong@google.com"],
        f"Hotel: {best_name}",
        f"Stay at {best_name}, address: {address}, from January 1st to January 5th.")
    print(f"Email sent to janeLong@google.com about {best_name}.")

main()
```