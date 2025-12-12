#!/bin/bash

# Create shared folders if they don't exist
mkdir -p data/input
mkdir -p data/output

echo "Running generator container..."
docker build -t generator ./generator
docker run --rm -v "$(pwd -W)/data:/data" generator

echo "Running processor container..."
docker build -t processor ./processor
docker run --rm -v "$(pwd -W)/data:/data" processor

# Copy summary.json to root for visibility
cp data/output/summary.json ./summary.json

echo "Pipeline complete."
