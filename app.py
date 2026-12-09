from web3 import Web3

GANACHE_URL = "http://127.0.0.1:8545"

w3 = Web3(Web3.HTTPProvider(GANACHE_URL))

if not w3.is_connected():
    print("Connection failed")
    exit()

print("Successfully connected to Ganache")

accounts = w3.eth.accounts

passenger = accounts[0]
driver = accounts[1]

print("Passenger:", passenger)
print("Driver:", driver)
