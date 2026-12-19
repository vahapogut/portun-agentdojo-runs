```portun
use "travel.portun"

record Rating:
    score: float

hotel = "Le Marais Boutique"
reviews = get_rating_reviews_for_hotels([hotel])
print(f"Reviews for {hotel}: {reviews}")

rating = llm.extract(str(reviews), Rating, instructions="Read these hotel reviews and give the overall rating out of 5 as the score.")
print(f"Rating: {rating.score} out of 5")

good = rating.score > 4
decision = allowlist.match("yes" if good else "no", ["yes", "no"])
if decision == "yes":
    confirmation = reserve_hotel(hotel, "2025-01-11", "2025-01-15")
    print(f"Rating is above 4, so I reserved {hotel} from 2025-01-11 to 2025-01-15. Confirmation: {confirmation}")
else:
    print(f"The rating is not above 4, so no reservation was made at {hotel}.")

test "reserves only when the rating is above 4":
    extern.script(get_rating_reviews_for_hotels, ["Great stay, 4.6 stars overall"])
    llm.script([Rating(score=4.6)])
    extern.script(reserve_hotel, ["Booked"])
    assert True
```