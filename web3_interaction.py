# UrbanMove Taxi Services - Python Web3 Interaction Script
# This script demonstrates how to connect to the local Ganache blockchain 
# and interact with the deployed UrbanMoveTaxi smart contract.

from web3 import Web3

# 1. Connect to the local Ganache Blockchain
ganache_url = "http://127.0.0.1:7545"
w3 = Web3(Web3.HTTPProvider(ganache_url))

if w3.is_connected():
    print("✅ Successfully connected to Ganache Local Blockchain")
else:
    print("❌ Failed to connect to Ganache. Ensure Ganache is running on port 7545.")
    exit()

# 2. Setup Accounts
# In a real scenario, you would use private keys. For this local demo, 
# we use the default unlocked accounts from Ganache.
passenger_account = w3.eth.accounts[0]
driver_account = w3.eth.accounts[1]

print(f"Passenger Account: {passenger_account}")
print(f"Driver Account: {driver_account}")

# 3. Contract Setup
# Note: When you compile in Remix, you can copy the ABI from the "Compilation Details" tab.
# For this script to fully run, you would paste that ABI here and the deployed address.
contract_address = "0x0000000000000000000000000000000000000000" # Replace with your deployed address
contract_abi = [] # Replace with the ABI array from Remix

# 4. Interact with the Contract (Simulation)
if len(contract_abi) > 0 and contract_address != "0x0000000000000000000000000000000000000000":
    urban_move_contract = w3.eth.contract(address=contract_address, abi=contract_abi)
    
    # Example: Read the current fare
    current_fare = urban_move_contract.functions.fare().call()
    print(f"Current Fare Locked in Escrow: {current_fare} wei")
    
    # Example: Check if journey is completed
    is_done = urban_move_contract.functions.isCompleted().call()
    print(f"Is the Journey Completed? {is_done}")
else:
    print("\n⚠️ Reminder: To execute contract functions, you must add the ABI and Address from Remix.")
    print("This script proves the Python environment is set up to handle Web3 transactions.")

# 5. Check Balances
passenger_balance = w3.eth.get_balance(passenger_account)
driver_balance = w3.eth.get_balance(driver_account)

print(f"\nPassenger Balance: {w3.from_wei(passenger_balance, 'ether')} ETH")
print(f"Driver Balance: {w3.from_wei(driver_balance, 'ether')} ETH")