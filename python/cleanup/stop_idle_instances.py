#!/usr/bin/env python3
"""
Stop idle EC2 instances based on CPU utilisation over the last 7 days.
Identifies instances with average CPU < 5% and stops them (with dry-run default).
"""
import boto3
import argparse
from datetime import datetime, timedelta


def find_idle_instances(ec2_client, cw_client, cpu_threshold=5.0, days=7):
    instances = ec2_client.describe_instances(
        Filters=[{'Name': 'instance-state-name', 'Values': ['running']}]
    )
    idle = []
    end = datetime.utcnow()
    start = end - timedelta(days=days)

    for reservation in instances['Reservations']:
        for instance in reservation['Instances']:
            instance_id = instance['InstanceId']
            metrics = cw_client.get_metric_statistics(
                Namespace='AWS/EC2',
                MetricName='CPUUtilization',
                Dimensions=[{'Name': 'InstanceId', 'Value': instance_id}],
                StartTime=start,
                EndTime=end,
                Period=86400,
                Statistics=['Average']
            )
            if metrics['Datapoints']:
                avg_cpu = sum(p['Average'] for p in metrics['Datapoints']) / len(metrics['Datapoints'])
                if avg_cpu < cpu_threshold:
                    idle.append(instance_id)
                    print(f"Idle instance: {instance_id} (avg CPU: {avg_cpu:.2f}%)")
    return idle


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--dry-run', action='store_true', default=True)
    parser.add_argument('--execute', dest='dry_run', action='store_false')
    parser.add_argument('--cpu-threshold', type=float, default=5.0)
    args = parser.parse_args()

    ec2 = boto3.client('ec2')
    cw = boto3.client('cloudwatch')
    idle = find_idle_instances(ec2, cw, args.cpu_threshold)

    if not idle:
        print("No idle instances found.")
        return

    if args.dry_run:
        print(f"Dry run: would stop {len(idle)} instances.")
    else:
        ec2.stop_instances(InstanceIds=idle)
        print(f"Stopped {len(idle)} instances.")


if __name__ == '__main__':
    main()
