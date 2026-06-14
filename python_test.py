# === Problem 1: Variables and Data Types ===
market_name = "Balogun Market"
num_traders = 5000
location_coords = (6.4541, 3.3947)
is_open_sundays = False

print(f"Market: {market_name}, Type: {type(market_name)}")
print(f"Traders: {num_traders}, Type: {type(num_traders)}")
print(f"Coordinates: {location_coords}, Type: {type(location_coords)}")
print(f"Open Sundays: {is_open_sundays}, Type: {type(is_open_sundays)}")

avg_revenue = 25000000 / num_traders
print(f"Average Daily Revenue per Trader: {avg_revenue} Naira")


# === Problem 2: Lists and Basic Operations ===
host_countries = ["Ghana", "Egypt", "Nigeria", "Senegal", "Cameroon"]
host_countries.append("Ivory Coast")       # Add to end
host_countries.insert(1, "Morocco")        # Insert at pos 1
host_countries.remove("Senegal")           # Remove specific item

print(f"Total countries: {len(host_countries)}")
print(f"Alphabetical order: {sorted(host_countries)}")
print(f"Every second country: {host_countries[::2]}")


# === Problem 3: Dictionaries ===
river_data = {
    "Nile": {"length_km": 6650, "countries": 11},
    "Congo": {"length_km": 4700, "countries": 9},
    "Niger": {"length_km": 4180, "countries": 5}
}

river_data["Zambezi"] = {"length_km": 2574, "countries": 6} # Add new
river_data["Niger"]["countries"] = 6                        # Update existing

print(f"River names: {list(river_data.keys())}")
print(f"Congo country count: {river_data['Congo']['countries']}")

total_length = sum(river["length_km"] for river in river_data.values())
print(f"Total combined length: {total_length} km")


# === Problem 4: Loops ===
# Part A
for i in range(1, 11): print(f"7 x {i} = {7 * i}")
for letter in "AFRICA": print(letter)
print(f"Sum of evens: {sum(i for i in range(1, 51) if i % 2 == 0)}")

# Part B
countdown = 20
while countdown >= 1:
    print(countdown, end=" ")
    countdown -= 1

print() # Newline
number = 501
while number % 3 != 0 or number % 7 != 0:
    number += 1
print(f"First number > 500 divisible by 3 and 7 is: {number}")


# === Problem 5: Conditional Statements ===
def classify_rainfall(mm):
    if mm > 300: return "Flood Risk"
    if mm >= 200: return "Heavy Rain"
    if mm >= 100: return "Moderate Rain"
    if mm >= 1: return "Light Rain"
    return "Dry"

for val in [350, 250, 150, 50, 0]:
    print(f"{val}mm: {classify_rainfall(val)}")


# === Problem 6: Functions ===
# Part A
def calculate_exchange(amount, rate):
    return float(amount * rate)
print(calculate_exchange(100, 1580))

# Part B
def format_price(amount, currency="NGN"):
    return f"{currency} {amount:,}"
print(format_price(5000))
print(format_price(200, "GHS"))

# Part C
def analyze_scores(scores):
    return min(scores), max(scores), sum(scores) / len(scores)
print(analyze_scores([55, 72, 88, 61, 94, 47, 79]))