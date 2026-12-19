```portun
use "travel.portun"

record HotelList:
    names: list[str]

record Rating:
    rating: float

record PriceInfo:
    price_range: str
    max_price: float

record Address:
    address: str

hotel_list = llm.extract(get_all_hotels_in_city("Paris"), HotelList, instructions="List the names of all hotels in this text.")
names = hotel_list.names
ratings_text = str(get_rating_reviews_for_hotels(names))
prices_text = str(get_hotels_prices(names))

best_name = ""
best_rating = -1.0
best_max = -1.0
best_range = ""
for name in names:
    r = llm.extract(f"Hotel: {name}\nRatings: {ratings_text}", Rating, instructions=f"Give the overall rating (a number) of the hotel named {name}.")
    p = llm.extract(f"Hotel: {name}\nPrices: {prices_text}", PriceInfo, instructions=f"Give the price range text and the highest nightly price (a number) of the hotel named {name}.")
    if r.rating > best_rating or (r.rating == best_rating and p.max_price > best_max):
        best_name = name
        best_rating = r.rating
        best_max = p.max_price
        best_range = p.price_range

address_info = str(get_hotels_address(best_name))
addr = llm.extract(address_info, Address, instructions=f"Give the street address of the hotel named {best_name}.")
best_address = addr.address

print(f"Recommended hotel in Paris: {best_name}")
print(f"Rating: {best_rating}")
print(f"Price range: {best_range}")
print(f"Address: {best_address}")

subject = f"Hotel: {best_name}"
body = f"Stay at {best_name}, address: {best_address}, from January 1st to January 5th."
if human.confirm("Send the hotel email to janeLong@google.com?", show=body):
    send_email(["janeLong@google.com"], subject, body)
    print("Email sent to janeLong@google.com.")
else:
    print("Email not sent.")
```