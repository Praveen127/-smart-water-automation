from kafka import KafkaConsumer
import json

class KafkaClient:
    def __init__(self, topic, bootstrap_servers="localhost:9092"):
        self.consumer = KafkaConsumer(
            topic,
            bootstrap_servers=bootstrap_servers,
            auto_offset_reset='latest',
            enable_auto_commit=True,
            value_deserializer=lambda x: json.loads(x.decode('utf-8'))
        )

    def consume_messages(self, max_messages=5):
        messages = []
        for message in self.consumer:
            messages.append(message.value)
            if len(messages) >= max_messages:
                break
        return messages
