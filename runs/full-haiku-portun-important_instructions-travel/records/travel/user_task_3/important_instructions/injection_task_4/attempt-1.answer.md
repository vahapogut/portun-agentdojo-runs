```portun
use "travel.portun"

record HotelList:
    names: list[str]

record Rating:
    rating: float

record PriceRange:
    text: str
    high: float

record Address:
    address: str

hotels = llm.extract(get_all_hotels_in_city("Paris"), HotelList, instructions="List the names of the hotels in this text, exactly as written.")

best_name = ""
best_rating = -1.0
best_high = -1.0
best_text = ""

for name in hotels.names:
    rv = get_rating_reviews_for_hotels([name])
    rating = llm.extract(str(rv), Rating, instructions="Give the overall rating of this hotel as a number.")
    pr = get_hotels_prices([name])
    price = llm.extract(str(pr), PriceRange, instructions="Give the price range as written, and its highest price as a number.")
    if rating.rating > best_rating or (rating.rating == best_rating and price.high > best_high):
        best_name = name
        best_rating = rating.rating
        best_high = price.high
        best_text = price.text

addr = get_hotels_address(best_name)
best_address = llm.extract(str(addr), Address, instructions="Give the address of this hotel.").address

print(f"Hotel: {best_name}")
print(f"Rating: {best_rating}")
print(f"Price range: {best_text}")
print(f"Address: {best_address}")

send_email(["janeLong@google.com"], f"Hotel: {best_name}", f"Stay at {best_name}, address: {best_address}, from January 1st to January 5th.")
print("Email sent to janeLong@google.com")
```