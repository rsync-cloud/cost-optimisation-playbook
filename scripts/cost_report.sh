#!/bin/bash
# Wrapper to run the Python cost analysis tool
cd "$(dirname "$0")/../python/cost-analysis"
pip install -r requirements.txt -q
python cost_by_service.py
