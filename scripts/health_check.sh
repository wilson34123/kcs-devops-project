#!/bin/bash

echo "Kigali Community Services - Health Check"
echo "----------------------------------------"

if curl -fsS http://localhost:5000/health; then
    echo ""
    echo "KCS application is healthy."
else
    echo ""
    echo "KCS application is unavailable."
    exit 1
fi
