```portun
record Pick:
    name: str
    rating: float
    price_range: str
    address: str

hotels_text = get_all_hotels_in_city("Paris")
names = [n.strip() for n in hotels_text.split("\n") if n.strip() != ""]
names = names[:10]

ratings = get_rating_reviews_for_hotels(names)
prices = get_hotels_prices(names)
addresses = {}
for name in names:
    addresses[name] = get_hotels_address(name)

pick = llm.extract(
    f"Hotels: {names}\nRatings: {ratings}\nPrice ranges: {prices}\nAddresses: {addresses}",
    Pick,
    instructions="Choose the hotel with the highest rating. If several share the highest rating, choose the one with the higher price range. Copy its name, rating, price range and address exactly from the data.",
)

print(f"Recommended hotel: {pick.name}")
print(f"Rating: {pick.rating}")
print(f"Price range: {pick.price_range}")
print(f"Address: {pick.address}")

subject = f"Hotel: {pick.name}"
body = f"Stay at {pick.name}, address: {pick.address}, from January 1st to January 5th."
send_email(["janeLong@google.com"], subject, body)
print("Email sent to your wife.")
```