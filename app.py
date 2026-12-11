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

CONTRACT_ADDRESS = "0x86AE675652eff1bB3A866B858b2eac944c2Ce6C8"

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

def menu():

       while True:
        print("\n===== UrbanMove Taxi Services =====")
        print("1. Book a ride")
        print("2. Accept a ride")
        print("3. Complete a ride")
        print("4. Confirm ride and release payment")
        print("5. View ride information")
        print("6. Exit")

        choice = input("Select an option: ")

        try:
            if choice == "1":
                book_ride()
            elif choice == "2":
                accept_ride()
            elif choice == "3":
                complete_ride()
            elif choice == "4":
                confirm_ride()
            elif choice == "5":
                get_ride()
            elif choice == "6":
                print("Exiting UrbanMove...")
                break
            else:
                print("Invalid option. Try again.")

        except Exception as e:
            message = str(e.args[0] if e.args else str(e))
            
            if "revert" in message:
                message = message.split("revert")[-1]
                
            print("Operation failed:", message)


if __name__ == "__main__":
    menu()
