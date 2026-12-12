# UrbanMove Blockchain CA2

## Project Overview
This repository contains the smart contract prototype, diagrams, and written analysis for the Distributed Digital Transactions CA2. The project simulates a blockchain-based booking and automated payment system for UrbanMove Taxi Services using Solidity.

## What the contract does
The `UrbanMoveTaxi.sol` smart contract allows a passenger to book a taxi by locking the fare in an escrow-like state. Once the journey is completed, the contract automatically releases the payment to the driver. It also includes a refund function if the journey is cancelled.

## How to run it
1. Open [Remix IDE](https://remix.ethereum.org).
2. Create a new file and paste the contents of `UrbanMoveTaxi.sol`.
3. Compile the contract using Solidity version ^0.8.0.
4. Deploy the contract by passing the driver's wallet address into the constructor.
5. Call `bookTaxi` (with a Value > 0) to simulate the fare.
6. Call `completeJourney` to release the funds to the driver.
