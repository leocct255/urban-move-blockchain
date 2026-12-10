from web3 import Web3
import json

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

CONTRACT_ADDRESS = 0xd2c3e3E6A2d77ead9D6e1D355afa86Ba6e1BC63e

with open("contracts/UrbanMoveABI.json", "r") as file:
    abi = json.load(file)

contract = w3.eth.contract(
    address=Web3.to_checksum_address(CONTRACT_ADDRESS),
    abi=abi
)

print("Successfully connected to UrbanMove contract")

ride = contract.functions.getRide().call()

print("Ride information:", ride)
