import random
import uuid
from datetime import date, timedelta
from decimal import Decimal

EC2_INSTANCES = [
    {"type": "t3.micro", "daily_cost": 0.27},
    {"type": "t3.small", "daily_cost": 0.54},
    {"type": "t3.medium", "daily_cost": 1.08},
    {"type": "t3.large", "daily_cost": 2.16},
    {"type": "t3.xlarge", "daily_cost": 4.32},
    {"type": "m5.large", "daily_cost": 2.50},
    {"type": "m5.xlarge", "daily_cost": 5.00},
    {"type": "c5.large", "daily_cost": 2.21},
    {"type": "r5.large", "daily_cost": 3.27},
]

RDS_INSTANCES = [
    {"class": "db.t3.micro", "engine": "postgres", "daily_cost": 0.47},
    {"class": "db.t3.small", "engine": "mysql", "daily_cost": 0.94},
    {"class": "db.t3.medium", "engine": "postgres", "daily_cost": 1.88},
    {"class": "db.r5.large", "engine": "postgres", "daily_cost": 5.90},
    {"class": "db.m5.large", "engine": "mysql", "daily_cost": 4.50},
]

EBS_TYPES = [
    {"type": "gp3", "per_gb_monthly": 0.08},
    {"type": "gp2", "per_gb_monthly": 0.10},
    {"type": "io1", "per_gb_monthly": 0.125},
    {"type": "st1", "per_gb_monthly": 0.045},
]

REGIONS = ["us-east-1", "us-west-2", "eu-west-1", "eu-central-1", "ap-southeast-1"]

S3_BUCKETS = [
    "app-logs", "data-lake", "backups", "media-assets",
    "analytics-output", "ml-training-data", "static-website",
]


def _vary(base: float, pct: float = 0.10) -> float:
    return base * random.uniform(1 - pct, 1 + pct)


def _weekend_factor(d: date) -> float:
    return 0.6 if d.weekday() >= 5 else 1.0


def generate_resources(
    num_ec2: int = 5,
    num_s3: int = 3,
    num_rds: int = 2,
    num_ebs: int = 6,
) -> list[dict]:
    resources = []

    for i in range(num_ec2):
        ec2 = random.choice(EC2_INSTANCES)
        region = random.choice(REGIONS)
        state = random.choice(["running"] * 8 + ["stopped"] * 2)
        resources.append({
            "resource_id": f"i-dummy{uuid.uuid4().hex[:12]}",
            "resource_type": "ec2",
            "name": f"dummy-ec2-{i+1}",
            "region": region,
            "status": state,
            "details": {
                "instance_type": ec2["type"],
                "state": state,
                "launch_time": (date.today() - timedelta(days=random.randint(30, 365))).isoformat(),
                "vpc_id": f"vpc-dummy{random.randint(1000, 9999)}",
                "platform": "Linux/UNIX",
                "_daily_cost": ec2["daily_cost"],
            },
        })

    for i in range(num_s3):
        bucket_name = random.choice(S3_BUCKETS) + f"-{random.randint(100, 999)}"
        size_gb = random.uniform(1, 500)
        resources.append({
            "resource_id": f"arn:aws:s3:::dummy-{bucket_name}",
            "resource_type": "s3",
            "name": f"dummy-{bucket_name}",
            "region": random.choice(REGIONS),
            "status": "available",
            "details": {
                "bucket_name": f"dummy-{bucket_name}",
                "storage_class": random.choice(["STANDARD", "STANDARD_IA", "GLACIER"]),
                "size_bytes": int(size_gb * 1024 * 1024 * 1024),
                "object_count": random.randint(100, 50000),
                "versioning": random.choice(["Enabled", "Disabled"]),
                "_size_gb": size_gb,
            },
        })

    for i in range(num_rds):
        rds = random.choice(RDS_INSTANCES)
        region = random.choice(REGIONS)
        storage_gb = random.choice([20, 50, 100, 200, 500])
        resources.append({
            "resource_id": f"arn:aws:rds:{region}:dummy:db:dummy-rds-{i+1}",
            "resource_type": "rds",
            "name": f"dummy-rds-{i+1}",
            "region": region,
            "status": "available",
            "details": {
                "engine": rds["engine"],
                "instance_class": rds["class"],
                "storage_gb": storage_gb,
                "multi_az": random.choice([True, False]),
                "engine_version": "16.1" if rds["engine"] == "postgres" else "8.0",
                "_daily_cost": rds["daily_cost"],
            },
        })

    for i in range(num_ebs):
        ebs = random.choice(EBS_TYPES)
        size_gb = random.choice([20, 50, 100, 200, 500, 1000])
        region = random.choice(REGIONS)
        resources.append({
            "resource_id": f"vol-dummy{uuid.uuid4().hex[:12]}",
            "resource_type": "ebs",
            "name": f"dummy-ebs-{i+1}",
            "region": region,
            "status": random.choice(["in-use"] * 7 + ["available"] * 3),
            "details": {
                "volume_type": ebs["type"],
                "size_gb": size_gb,
                "iops": 3000 if ebs["type"] in ("gp3", "io1") else None,
                "throughput_mbps": 125 if ebs["type"] == "gp3" else None,
                "attached_to": f"i-dummy{random.randint(100000, 999999)}" if random.random() > 0.3 else None,
                "state": "in-use" if random.random() > 0.3 else "available",
                "_per_gb_monthly": ebs["per_gb_monthly"],
                "_size_gb": size_gb,
            },
        })

    return resources


def generate_cost_records(resources: list[dict], days_back: int = 90) -> list[dict]:
    records = []
    today = date.today()

    service_name_map = {
        "ec2": "AmazonEC2",
        "s3": "AmazonS3",
        "rds": "AmazonRDS",
        "ebs": "AmazonEBS",
    }

    for res in resources:
        rtype = res["resource_type"]
        details = res.get("details", {})
        service_name = service_name_map.get(rtype, f"Amazon{rtype.upper()}")

        if rtype == "ec2":
            base_daily = details.get("_daily_cost", 2.0)
            is_stopped = details.get("state") == "stopped"
        elif rtype == "s3":
            size_gb = details.get("_size_gb", 10)
            base_daily = (size_gb * 0.023) / 30
        elif rtype == "rds":
            base_daily = details.get("_daily_cost", 3.0)
            if details.get("multi_az"):
                base_daily *= 2
        elif rtype == "ebs":
            per_gb = details.get("_per_gb_monthly", 0.08)
            size_gb = details.get("_size_gb", 100)
            base_daily = (per_gb * size_gb) / 30
        else:
            base_daily = 1.0

        for day_offset in range(days_back, 0, -1):
            record_date = today - timedelta(days=day_offset)
            wf = _weekend_factor(record_date)

            if rtype == "ec2" and is_stopped:
                daily_cost = base_daily * 0.05 * _vary(1.0, 0.02)
            else:
                daily_cost = _vary(base_daily, 0.12) * wf

            trend_factor = 1.0 + (days_back - day_offset) * 0.001
            daily_cost *= trend_factor

            records.append({
                "service_name": service_name,
                "amount": round(daily_cost, 4),
                "currency": "USD",
                "period_start": record_date,
                "period_end": record_date + timedelta(days=1),
                "granularity": "daily",
            })

    return records
