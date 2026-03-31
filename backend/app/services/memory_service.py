import json
from typing import List, Dict

from app.core.config import USE_S3, S3_BUCKET, MEMORY_DIR

if USE_S3:
    import boto3
    from botocore.exceptions import ClientError
    s3_client = boto3.client("s3")


def _key(session_id: str) -> str:
    return f"{session_id}.json"


def load_conversation(session_id: str) -> List[Dict]:
    if USE_S3:
        try:
            response = s3_client.get_object(Bucket=S3_BUCKET, Key=_key(session_id))
            return json.loads(response["Body"].read().decode("utf-8"))
        except ClientError as e:
            if e.response["Error"]["Code"] == "NoSuchKey":
                return []
            raise
    else:
        file_path = MEMORY_DIR / _key(session_id)
        if file_path.exists():
            with open(file_path, "r", encoding="utf-8") as f:
                return json.load(f)
        return []


def save_conversation(session_id: str, messages: List[Dict]):
    if USE_S3:
        s3_client.put_object(
            Bucket=S3_BUCKET,
            Key=_key(session_id),
            Body=json.dumps(messages, indent=2),
            ContentType="application/json",
        )
    else:
        file_path = MEMORY_DIR / _key(session_id)
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(messages, f, indent=2, ensure_ascii=False)
