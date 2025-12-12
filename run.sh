#!/bin/bash
docker build -t log-analyzer -f docker/Dockerfile .
docker run --rm log-analyzer
