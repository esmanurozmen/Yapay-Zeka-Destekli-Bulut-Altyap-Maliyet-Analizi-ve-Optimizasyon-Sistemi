import logging
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from functools import partial

import boto3
from botocore.exceptions import ClientError, NoCredentialsError

logger = logging.getLogger(__name__)
_executor = ThreadPoolExecutor(max_workers=4)


def _get_session() -> boto3.Session:
    from app.config import get_settings
    settings = get_settings()
    return boto3.Session(
        aws_access_key_id=settings.aws_access_key_id or None,
        aws_secret_access_key=settings.aws_secret_access_key or None,
        region_name=settings.aws_default_region,
    )


def _fetch_ec2_instances(session: boto3.Session, region: str) -> list[dict]:
    ec2 = session.client("ec2", region_name=region)
    resources = []
    try:
        paginator = ec2.get_paginator("describe_instances")
        for page in paginator.paginate():
            for reservation in page["Reservations"]:
                for inst in reservation["Instances"]:
                    name_tag = ""
                    for tag in inst.get("Tags", []):
                        if tag["Key"] == "Name":
                            name_tag = tag["Value"]
                            break
                    resources.append({
                        "resource_id": inst["InstanceId"],
                        "resource_type": "ec2",
                        "name": name_tag or inst["InstanceId"],
                        "region": region,
                        "status": inst["State"]["Name"],
                        "details": {
                            "instance_type": inst.get("InstanceType"),
                            "state": inst["State"]["Name"],
                            "launch_time": inst.get("LaunchTime", "").isoformat() if inst.get("LaunchTime") else None,
                            "vpc_id": inst.get("VpcId"),
                            "platform": inst.get("PlatformDetails", "Linux/UNIX"),
                        },
                    })
    except (ClientError, NoCredentialsError) as e:
        logger.error("EC2 fetch error in %s: %s", region, e)
    return resources


def _fetch_s3_buckets(session: boto3.Session) -> list[dict]:
    s3 = session.client("s3")
    resources = []
    try:
        response = s3.list_buckets()
        for bucket in response.get("Buckets", []):
            bucket_name = bucket["Name"]
            try:
                location = s3.get_bucket_location(Bucket=bucket_name)
                region = location.get("LocationConstraint") or "us-east-1"
            except ClientError:
                region = "unknown"

            size_bytes = 0
            object_count = 0
            try:
                cw = session.client("cloudwatch", region_name=region if region != "unknown" else "us-east-1")
                end_time = datetime.now(timezone.utc)
                start_time = end_time - timedelta(days=2)

                size_resp = cw.get_metric_statistics(
                    Namespace="AWS/S3",
                    MetricName="BucketSizeBytes",
                    Dimensions=[
                        {"Name": "BucketName", "Value": bucket_name},
                        {"Name": "StorageType", "Value": "StandardStorage"},
                    ],
                    StartTime=start_time,
                    EndTime=end_time,
                    Period=86400,
                    Statistics=["Average"],
                )
                if size_resp["Datapoints"]:
                    size_bytes = int(size_resp["Datapoints"][-1]["Average"])

                count_resp = cw.get_metric_statistics(
                    Namespace="AWS/S3",
                    MetricName="NumberOfObjects",
                    Dimensions=[
                        {"Name": "BucketName", "Value": bucket_name},
                        {"Name": "StorageType", "Value": "AllStorageTypes"},
                    ],
                    StartTime=start_time,
                    EndTime=end_time,
                    Period=86400,
                    Statistics=["Average"],
                )
                if count_resp["Datapoints"]:
                    object_count = int(count_resp["Datapoints"][-1]["Average"])
            except (ClientError, Exception) as e:
                logger.warning("S3 metrics fetch error for %s: %s", bucket_name, e)

            resources.append({
                "resource_id": f"arn:aws:s3:::{bucket_name}",
                "resource_type": "s3",
                "name": bucket_name,
                "region": region,
                "status": "available",
                "details": {
                    "bucket_name": bucket_name,
                    "storage_class": "STANDARD",
                    "size_bytes": size_bytes,
                    "object_count": object_count,
                    "creation_date": bucket.get("CreationDate", "").isoformat() if bucket.get("CreationDate") else None,
                },
            })
    except (ClientError, NoCredentialsError) as e:
        logger.error("S3 fetch error: %s", e)
    return resources


def _fetch_rds_instances(session: boto3.Session, region: str) -> list[dict]:
    rds = session.client("rds", region_name=region)
    resources = []
    try:
        paginator = rds.get_paginator("describe_db_instances")
        for page in paginator.paginate():
            for db_inst in page["DBInstances"]:
                resources.append({
                    "resource_id": db_inst["DBInstanceArn"],
                    "resource_type": "rds",
                    "name": db_inst["DBInstanceIdentifier"],
                    "region": region,
                    "status": db_inst["DBInstanceStatus"],
                    "details": {
                        "engine": db_inst.get("Engine"),
                        "instance_class": db_inst.get("DBInstanceClass"),
                        "storage_gb": db_inst.get("AllocatedStorage"),
                        "multi_az": db_inst.get("MultiAZ", False),
                        "engine_version": db_inst.get("EngineVersion"),
                    },
                })
    except (ClientError, NoCredentialsError) as e:
        logger.error("RDS fetch error in %s: %s", region, e)
    return resources


def _fetch_ebs_volumes(session: boto3.Session, region: str) -> list[dict]:
    ec2 = session.client("ec2", region_name=region)
    resources = []
    try:
        paginator = ec2.get_paginator("describe_volumes")
        for page in paginator.paginate():
            for vol in page["Volumes"]:
                name_tag = ""
                for tag in vol.get("Tags", []):
                    if tag["Key"] == "Name":
                        name_tag = tag["Value"]
                        break
                attached_to = None
                if vol.get("Attachments"):
                    attached_to = vol["Attachments"][0].get("InstanceId")
                resources.append({
                    "resource_id": vol["VolumeId"],
                    "resource_type": "ebs",
                    "name": name_tag or vol["VolumeId"],
                    "region": region,
                    "status": vol["State"],
                    "details": {
                        "volume_type": vol.get("VolumeType"),
                        "size_gb": vol.get("Size"),
                        "iops": vol.get("Iops"),
                        "throughput_mbps": vol.get("Throughput"),
                        "attached_to": attached_to,
                        "state": vol["State"],
                    },
                })
    except (ClientError, NoCredentialsError) as e:
        logger.error("EBS fetch error in %s: %s", region, e)
    return resources


async def fetch_all_resources() -> list[dict]:
    import asyncio
    from app.config import get_settings

    session = _get_session()
    region = get_settings().aws_default_region
    loop = asyncio.get_running_loop()

    ec2_task = loop.run_in_executor(_executor, partial(_fetch_ec2_instances, session, region))
    s3_task = loop.run_in_executor(_executor, partial(_fetch_s3_buckets, session))
    rds_task = loop.run_in_executor(_executor, partial(_fetch_rds_instances, session, region))
    ebs_task = loop.run_in_executor(_executor, partial(_fetch_ebs_volumes, session, region))

    results = await asyncio.gather(ec2_task, s3_task, rds_task, ebs_task, return_exceptions=True)

    all_resources = []
    for result in results:
        if isinstance(result, Exception):
            logger.error("Resource fetch error: %s", result)
        else:
            all_resources.extend(result)

    return all_resources
