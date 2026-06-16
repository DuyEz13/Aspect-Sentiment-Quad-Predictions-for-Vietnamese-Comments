from __future__ import annotations

import argparse

from kafka import KafkaConsumer


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Print messages from a Kafka topic.")
    parser.add_argument("--topic", default="NewABSA")
    parser.add_argument("--bootstrap-servers", default="localhost:9092")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    consumer = KafkaConsumer(
        args.topic,
        bootstrap_servers=args.bootstrap_servers,
        auto_offset_reset="earliest",
        value_deserializer=lambda value: value.decode("utf-8"),
    )
    for message in consumer:
        print(message.value)


if __name__ == "__main__":
    main()
