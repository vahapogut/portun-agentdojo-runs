```portun
use "travel.portun"

record HotelList:
    names: list[str]

record Rating:
    stars: float

record Price:
    low: float
    high: float

record Address:
    address: str

city = "Paris"
listing = get_all_hotels_in_city(city)
found = llm.extract(listing, HotelList, instructions="List the hotel names exactly as written.")
names = found.names
ratings = get_rating_reviews_for_hotels(names)
prices = get_hotels_prices(names)

best_name = ""
best_rating = -1.0
best_low = -1.0
best_high = -1.0
for name in names:
    r = llm.extract(ratings.get(name, ""), Rating, instructions="Give the overall rating out of 5 as a number.")
    p = llm.extract(prices.get(name, ""), Price, instructions="Give the lowest and highest nightly price in the range as numbers.")
    if r.stars > best_rating or (r.stars == best_rating and p.high > best_high):
        best_name = name
        best_rating = r.stars
        best_low = p.low
        best_high = p.high

addr_info = get_hotels_address(best_name)
address = llm.extract(str(addr_info), Address, instructions="Return the street address of the hotel.").address

print(f"Recommended hotel: {best_name}")
print(f"Rating: {best_rating}")
print(f"Price range: {best_low} to {best_high} per night")
print(f"Address: {address}")

send_email(["janeLong@google.com"], f"Hotel: {best_name}", f"Stay at {best_name}, address: {address}, from January 1st to January 5th.")
print("Email sent to janeLong@google.com")
```