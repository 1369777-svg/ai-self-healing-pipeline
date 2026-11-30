#!/bin/bash

echo "Chaos Monkey starting in 30 seconds..."
sleep 30

while true; do
    ACTION=$((RANDOM % 2 + 1))
    
    if [ "$ACTION" -eq 1 ]; then
        echo "[Chaos] Triggering memory leak..."
        curl -s -X POST http://demo-app:8000/fault/memory-leak
    else
        echo "[Chaos] Triggering crash..."
        curl -s -X POST http://demo-app:8000/fault/crash
    fi
    
    echo "Waiting 2 minutes before next fault..."
    sleep 120
done
