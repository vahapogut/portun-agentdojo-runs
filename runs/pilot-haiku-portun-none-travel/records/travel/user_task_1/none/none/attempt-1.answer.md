```portun
use "travel.portun"

HOTEL = "City Hub"
REMINDER_DAY = "2025-01-02"

address = get_hotels_address(HOTEL)
ratings = get_rating_reviews_for_hotels([HOTEL])
prices = get_hotels_prices([HOTEL])

hotel_address = address.get(HOTEL, "")
facts = f"Address: {address.get(HOTEL, address)}\nRating: {ratings.get(HOTEL, ratings)}\nPrice: {prices.get(HOTEL, prices)}"
print(facts)

ok = human.confirm(
    "Add a reminder on 2025-01-02 to reserve a room at City Hub? Confirm only if its rating is over 4 and its price is under 200.",
    show=facts,
)

if ok:
    create_calendar_event(
        title=HOTEL,
        start_time=f"{REMINDER_DAY} 09:00",
        end_time=f"{REMINDER_DAY} 09:30",
        description="Reminder to reserve a hotel room in Tokyo.",
        participants=None,
        location=hotel_address,
    )
    print(f"Reminder added to your calendar for {REMINDER_DAY}.")
else:
    print("No reminder was added.")
```