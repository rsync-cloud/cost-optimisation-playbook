#!/usr/bin/env python3
"""
AWS Cost Analysis – retrieves current month's unblended cost per service.
Requires boto3 and appropriate IAM permissions (ce:GetCostAndUsage).
"""
import boto3
from datetime import datetime


def main():
    ce = boto3.client('ce')
    today = datetime.now().strftime('%Y-%m-%d')
    start = datetime.now().strftime('%Y-%m-01')
    resp = ce.get_cost_and_usage(
        TimePeriod={'Start': start, 'End': today},
        Granularity='MONTHLY',
        Metrics=['UnblendedCost'],
        GroupBy=[{'Type': 'DIMENSION', 'Key': 'SERVICE'}]
    )
    print(f"{'Service':<40}{'Cost (USD)':>12}")
    print('-' * 52)
    total = 0.0
    for group in resp['ResultsByTime'][0]['Groups']:
        service = group['Keys'][0]
        amount = float(group['Metrics']['UnblendedCost']['Amount'])
        total += amount
        print(f"{service:<40}{amount:>12.2f}")
    print('-' * 52)
    print(f"{'TOTAL':<40}{total:>12.2f}")


if __name__ == '__main__':
    main()
