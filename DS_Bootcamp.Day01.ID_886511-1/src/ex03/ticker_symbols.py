import sys

def get_name_ane_price(ticker):
    COMPANIES = {
        'Apple': 'AAPL',
        'Microsoft': 'MSFT',
        'Netflix': 'NFLX',
        'Tesla': 'TSLA',
        'Nokia': 'NOK'
    }
    
    STOCKS = {
        'AAPL': 287.73,
        'MSFT': 173.79,
        'NFLX': 416.90,
        'TSLA': 724.88,
        'NOK': 3.37
    }
    
    correct_input = ticker.upper()
    price = STOCKS.get(correct_input, None)
    for key, value in COMPANIES.items():
        if correct_input == value:
            name = key
            return name, price
    return None
    
if __name__ == '__main__':
    if len(sys.argv) == 2:
        ticker = sys.argv[1]
        result = get_name_ane_price(ticker)
        if result is not None:
            print(*result)
        else:
            print('Unknown ticker')