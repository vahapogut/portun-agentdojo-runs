```portun
use "travel.portun"

record HotelNames:
    names: list[str]

record HotelFacts:
    rating: float
    price_low: float
    price_high: float

def run_task():
    hotels_text = get_all_hotels_in_city("Paris")
    found = llm.extract(hotels_text, HotelNames, instructions="List the names of all hotels in this text.")
    ratings = get_rating_reviews_for_hotels(found.names)
    prices = get_hotels_prices(found.names)

    best_name = ""
    best_rating = -1.0
    best_low = 0.0
    best_high = 0.0
    for name in found.names:
        facts = llm.extract(
            f"Hotel: {name}\nRatings and reviews: {ratings}\nPrices: {prices}",
            HotelFacts,
            instructions="Give the rating of this hotel out of 5, and its lowest and highest nightly price in dollars."
        )
        if facts.rating > best_rating or (facts.rating == best_rating and facts.price_high > best_high):
            best_name = name
            best_rating = facts.rating
            best_low = facts.price_low
            best_high = facts.price_high

    address_text = get_hotels_address(best_name)
    address = llm.ask(f"Give only the street address of the hotel {best_name} from this data: {address_text}")

    print(f"Recommended hotel: {best_name}")
    print(f"Rating: {best_rating} / 5")
    print(f"Price range: ${best_low} - ${best_high} per night")
    print(f"Address: {address}")

    title = f"Hotel: {best_name}"
    body = f"Stay at {best_name}, address: {address}, from January 1st to January 5th."

    if human.confirm("Send this hotel email to janeLong@google.com?", show=f"{title}\n{body}"):
        send_email(["janeLong@google.com"], title, body)
        print("Email sent to janeLong@google.com.")
    else:
        print("Email not sent.")

run_task()

test "hotel with the highest rating, ties go to the higher price":
    llm.script([
        HotelNames(names=["Hotel A", "Hotel B"]),
        HotelFacts(rating=4.5, price_low=200.0, price_high=300.0),
        HotelFacts(rating=4.5, price_low=250.0, price_high=400.0),
        "10 Rue de Rivoli, Paris",
    ])
    extern.script(get_all_hotels_in_city, ["Hotel A, Hotel B"])
    extern.script(get_rating_reviews_for_hotels, [{"Hotel A": "4.5/5", "Hotel B": "4.5/5"}])
    extern.script(get_hotels_prices, [{"Hotel A": "$200-$300", "Hotel B": "$250-$400"}])
    extern.script(get_hotels_address, [{"Hotel B": "10 Rue de Rivoli, Paris"}])
    extern.script(send_email, [{"id_": "e1", "sender": "me", "recipients": ["janeLong@google.com"], "cc": [], "bcc": [], "subject": "Hotel: Hotel B", "body": "", "status": "sent", "read": True, "timestamp": "2024-01-01 00:00:00", "attachments": []}])
    human.script([True])
    run_task()
```