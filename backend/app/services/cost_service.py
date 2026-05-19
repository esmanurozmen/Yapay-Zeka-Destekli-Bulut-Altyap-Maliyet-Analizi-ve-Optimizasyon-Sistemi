import logging
from datetime import date, timedelta

import boto3
from botocore.exceptions import ClientError, NoCredentialsError

logger = logging.getLogger(__name__)


def _get_session() -> boto3.Session:
    from app.config import get_settings
    settings = get_settings()
    return boto3.Session(
        aws_access_key_id=settings.aws_access_key_id or None,
        aws_secret_access_key=settings.aws_secret_access_key or None,
        region_name=settings.aws_default_region,
    )


async def fetch_cost_and_usage(
    start_date: date | None = None,
    end_date: date | None = None,
    granularity: str = "DAILY",
) -> list[dict]:
    import asyncio
    from concurrent.futures import ThreadPoolExecutor
    from functools import partial

    if end_date is None:
        end_date = date.today()
    if start_date is None:
        start_date = end_date - timedelta(days=30)

    def _fetch(s_date: date, e_date: date, gran: str) -> list[dict]:
        session = _get_session()
        ce = session.client("ce", region_name="us-east-1")
        records = []
        try:
            response = ce.get_cost_and_usage(
                TimePeriod={
                    "Start": s_date.isoformat(),
                    "End": e_date.isoformat(),
                },
                Granularity=gran,
                Metrics=["UnblendedCost"],
                GroupBy=[{"Type": "DIMENSION", "Key": "SERVICE"}],
            )

            for result_by_time in response.get("ResultsByTime", []):
                period_start_str = result_by_time["TimePeriod"]["Start"]
                period_end_str = result_by_time["TimePeriod"]["End"]
                for group in result_by_time.get("Groups", []):
                    service_name = group["Keys"][0]
                    amount = group["Metrics"]["UnblendedCost"]["Amount"]
                    currency = group["Metrics"]["UnblendedCost"]["Unit"]
                    records.append({
                        "service_name": service_name,
                        "amount": float(amount),
                        "currency": currency,
                        "period_start": date.fromisoformat(period_start_str),
                        "period_end": date.fromisoformat(period_end_str),
                        "granularity": gran.lower(),
                    })
        except (ClientError, NoCredentialsError) as e:
            logger.error("Cost Explorer error: %s", e)
        return records

    loop = asyncio.get_running_loop()
    with ThreadPoolExecutor(max_workers=1) as executor:
        records = await loop.run_in_executor(
            executor, partial(_fetch, start_date, end_date, granularity)
        )
    return records


async def get_cost_by_service(
    start_date: date | None = None,
    end_date: date | None = None,
) -> dict:
    records = await fetch_cost_and_usage(start_date, end_date, "MONTHLY")
    by_service: dict[str, float] = {}
    for rec in records:
        svc = rec["service_name"]
        by_service[svc] = by_service.get(svc, 0.0) + rec["amount"]
    return by_service
