#!/bin/bash

# UrbanMove Taxi Services - Local Blockchain Startup Script
# This script initializes Ganache with specific parameters for the CA2 prototype.

echo "=================================================="
echo "Starting UrbanMove Local Blockchain (Ganache)..."
echo "Network ID: 1337"
echo "RPC Server: http://127.0.0.1:7545"
echo "=================================================="

# Start Ganache CLI with 10 accounts, 1000 ETH each, on port 7545
ganache-cli -p 7545 -i 1337 -a 10 -e 1000

# Note: If you have the Ganache GUI installed instead of the CLI, 
# you would simply open the app, but this script documents the required configuration.