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

CONTRACT_ADDRESS = 0x41ffF5E788316D0698D01142E7b83B517afAE880

with open("contracts/UrbanMoveABI.json", "r") as file:
    abi = json.load(file)

contract = w3.eth.contract(
    address=Web3.to_checksum_address(CONTRACT_ADDRESS),
    abi=abi
)

print("Successfully connected to UrbanMove contract")

ride = contract.functions.getRide().call()

print("Ride information:", ride)

def book_ride():
    amount = input("Enter ride fare in ETH: ")

    tx = contract.functions.bookRide().transact({
        "from": passenger,
        "value": w3.to_wei(amount, "ether")
    })

    receipt = w3.eth.wait_for_transaction_receipt(tx)

    if receipt.status == 1:
        print("Ride successfully booked.")


def accept_ride():
    tx = contract.functions.acceptRide().transact({
        "from": driver
    })

    receipt = w3.eth.wait_for_transaction_receipt(tx)

    if receipt.status == 1:
        print("Ride successfully accepted.")


def complete_ride():
    tx = contract.functions.completeRide().transact({
        "from": driver
    })

    receipt = w3.eth.wait_for_transaction_receipt(tx)

    if receipt.status == 1:
        print("Ride successfully completed.")


def confirm_ride():
    tx = contract.functions.confirmRide().transact({
        "from": passenger
    })

    receipt = w3.eth.wait_for_transaction_receipt(tx)

    if receipt.status == 1:
        print("Ride confirmed and payment released.")


def get_ride():
    ride = contract.functions.getRide().call()

    statuses = [
        "Available",
        "Booked",
        "Accepted",
        "Completed",
        "Paid"
    ]

    print("\n--- Ride Information ---")
    print("Passenger:", ride[0])
    print("Driver:", ride[1])
    print("Fare:", w3.from_wei(ride[2], "ether"), "ETH")
    print("Status:", statuses[ride[3]])
