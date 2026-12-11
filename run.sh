#!/bin/bash

cd "$(dirname "$0")" || exit 1

echo "Starting UrbanMove Taxi Services..."

if [ ! -d "venv" ]; then
    python3 -m venv venv
fi

source venv/bin/activate

pip install -q -r requirements.txt || exit 1

python3 app.py