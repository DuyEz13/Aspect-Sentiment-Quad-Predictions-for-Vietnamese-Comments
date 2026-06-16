from __future__ import annotations

import argparse
from json import dumps
from pathlib import Path
from time import sleep

from kafka import KafkaProducer


ROOT_DIR = Path(__file__).resolve().parents[2]
DEFAULT_DATA_PATH = ROOT_DIR / "data" / "raw" / "newstream.txt"


def read_comments(data_path: Path) -> list[str]:
    comments: list[str] = []
    with data_path.open("r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            words, _labels = line.split("####", maxsplit=1)
            comments.append(words)
    return comments


def produce_comments(
    comments: list[str],
    topic: str,
    bootstrap_servers: str,
    delay_seconds: float,
) -> None:
    producer = KafkaProducer(
        bootstrap_servers=bootstrap_servers,
        value_serializer=lambda value: dumps(value, ensure_ascii=False).encode("utf-8"),
    )
    try:
        for index, comment in enumerate(comments, start=1):
            producer.send(topic, comment)
            print(f"sent {index}/{len(comments)}: {comment}")
            if delay_seconds > 0:
                sleep(delay_seconds)
        producer.flush()
    finally:
        producer.close()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Send ABSA comments to a Kafka topic.")
    parser.add_argument("--data-path", type=Path, default=DEFAULT_DATA_PATH)
    parser.add_argument("--topic", default="NewABSA")
    parser.add_argument("--bootstrap-servers", default="localhost:9092")
    parser.add_argument("--delay-seconds", type=float, default=0.0)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    comments = read_comments(args.data_path)
    produce_comments(comments, args.topic, args.bootstrap_servers, args.delay_seconds)


if __name__ == "__main__":
    main()
