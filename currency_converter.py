import requests

def main():
    url = "https://api.exchangerate-api.com/v4/latest/USD"
    try:
        response = requests.get(url)
        data = response.json()
        rate = data['rates']['RUB']
        print(f"1 USD = {rate:.2f} RUB")
    except Exception as e:
        print(f"Ошибка: {e}")

if __name__ == "__main__":
    main()
