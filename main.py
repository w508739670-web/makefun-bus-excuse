# One-sentence excuse, spoken by the bus itself: writes /output/entry.txt
import os
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write("Sorry, I saw you waving — but the woman in the yellow coat had just yanked the cord, a delivery bike was living in my right mirror, and braking for both of you would have cost me the green light I chase every morning at 8:12.\n")
