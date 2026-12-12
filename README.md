# UrbanMove Taxi Services – Blockchain Prototype

## Project Overview

UrbanMove is a blockchain-based prototype designed to manage taxi bookings, journey confirmation and secure payments using Ethereum smart contracts.

This project was developed for the Distributed Digital Transactions module at CCT College Dublin.

## Technologies Used

- Solidity 0.8.19
- Python
- Web3.py
- Ganache
- Remix IDE
- MetaMask
- Bash Shell Script
- Git and GitHub

## Main Features

- Book a taxi ride and deposit payment.
- Allow the authorised driver to accept and complete a ride.
- Confirm the journey and release payment.
- View journey information and status.
- Prevent unauthorised operations.
- Prevent duplicate payments.
- Handle invalid menu options.

## How to Run

1. Start Ganache on port 8545.
2. Connect Remix IDE to Ganache.
3. Compile and deploy the UrbanMove smart contract.
4. Use the second Ganache account as the driver.
5. Update the contract address in `app.py`.
6. Run the following commands:

```bash
chmod +x run.sh
./run.sh
```

The shell script prepares the Python environment, installs the required dependencies and starts the interactive menu.

## Testing

| Test | Result |
|---|---|
| Initial ride information | Passed |
| Ride booking | Passed |
| Ride acceptance | Passed |
| Ride completion | Passed |
| Payment release | Passed |
| Duplicate payment prevention | Passed |
| Invalid menu option | Passed |
| Shell script execution | Passed |

## Limitations

- The prototype runs on a local blockchain.
- Each contract deployment supports one ride.
- Real-world identity verification and GPS tracking are not implemented.
- The system is an academic prototype, not a production-ready application.

## Author

Leonardo Gomes

Third-Year Computing Student

CCT College Dublin
