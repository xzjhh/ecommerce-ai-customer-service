import uuid
from datetime import datetime, UTC


def get_uid(prefix: str) -> str:
    return f"{prefix}_{uuid.uuid4().hex}"

#返回当前 UTC 时间，且带时区信息
def get_utcnow() -> datetime:
    return datetime.now(tz=UTC)
