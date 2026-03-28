import ccxt
import time

exchange = ccxt.binance({
    'options': {'defaultType': 'future'}
})

usdt_pairs = []

def list_futures_markets():
  print("Listando mercados futuros...")

  try:
    markets = exchange.load_markets()

    for symbol in markets:
      if symbol.endswith('/USDT'):
        usdt_pairs.append(symbol)

    print(f"\nSe encontraron {len(usdt_pairs)} pares de USDT en Futuros:")
    print("-" * 30)
      
  except Exception as e:
    print(f"Error al conectar: {e}")

def check_market(symbol):
  print(f"Monitoreando {symbol}...")
  
  try:
    ticker = exchange.fetch_ticker(symbol)
    last_price = ticker['last']
    print(ticker);
    print(f"Precio actual: {last_price}")
              
  except Exception as e:
    print(f"Error al conectar: {e}")

# Bucle principal
if __name__ == "__main__":
  list_futures_markets()
  while True:
    check_market()
    time.sleep(2)