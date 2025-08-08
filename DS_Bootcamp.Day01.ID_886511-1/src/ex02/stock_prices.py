import sys

def get_price(company):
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
    
    correct_input = company.title()
    
    if correct_input in COMPANIES:
        stocks_index =  COMPANIES[correct_input]
        return STOCKS.get(stocks_index, None)
    return None
    
if __name__ == '__main__':
    if len(sys.argv) == 2:
        company = sys.argv[1]
        price = get_price(company)
        if price is not None:
            print(price)
        else:
            print('Unknown company')