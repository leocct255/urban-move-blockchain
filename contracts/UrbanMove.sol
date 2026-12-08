// SPDX-License-Identifier: MIT
pragma solidity ^0.8.19;

contract UrbanMove {

    address public passenger;
    address public driver;
    uint256 public fare;

    enum RideStatus {
        Available,
        Booked,
        Accepted,
        Completed,
        Paid
    }

    RideStatus public status;
    
    event RideBooked(address indexed passenger, uint256 fare);
    event RideAccepted(address indexed driver);
    event RideCompleted(address indexed driver);
    event PaymentReleased(address indexed driver, uint256 amount);

  constructor(address _driver) {
    require(_driver != address(0), "Invalid driver address");

    driver = _driver;
    status = RideStatus.Available;
}

    function bookRide() public payable {
    require(status == RideStatus.Available, "Ride unavailable");
    require(msg.value > 0, "Payment required");
    require(msg.sender != driver, "Driver cannot book");

    passenger = msg.sender;
    fare = msg.value;
    status = RideStatus.Booked;
    emit RideBooked(passenger, fare);
}

    function acceptRide() public {
    require(msg.sender == driver, "Only driver can accept");
    require(status == RideStatus.Booked, "Ride not booked");

    status = RideStatus.Accepted;
    emit RideAccepted(driver);
}

    function completeRide() public {
    require(msg.sender == driver, "Only driver can complete");
    require(status == RideStatus.Accepted, "Ride not accepted");

    status = RideStatus.Completed;

    emit RideCompleted(driver);
}

    function confirmRide() public {
    require(msg.sender == passenger, "Only passenger can confirm");
    require(status == RideStatus.Completed, "Ride not completed");

    status = RideStatus.Paid;

    (bool success, ) = payable(driver).call{value: fare}("");
    require(success, "Payment failed");

    emit PaymentReleased(driver, fare);
}

    function getRide() public view returns (
    address,
    address,
    uint256,
    RideStatus
) {
    return (passenger, driver, fare, status);
}
}
