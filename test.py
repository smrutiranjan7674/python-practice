import requests


def convert_currency(amount, from_curr, to_curr):
    url = f"https://api.exchangerate-api.com/v4/latest/{from_curr}"
    data = requests.get(url).json()
    rate = data['rates'][to_curr]
    return round(amount * rate, 2)


print(convert_currency(1000, 'INR', 'EUR'))  # ₹1000 to $
