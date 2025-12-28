# Import Redis library to communicate with Redis server
import redis

# Import Django to manually initialize it (since we are outside manage.py)
import django

# Import OS module to set environment variables
import os


# Tell Django which settings file to use
# This is mandatory when running Django code outside manage.py
os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    "payment_service.settings"
)

# Initialize Django (load settings, apps, database, ORM)
django.setup()


# Import Payment model AFTER Django setup
# If imported before django.setup(), it will crash
from payments.models import Payment


# Create a Redis client connection
# host="localhost" → Redis is running locally
# port=6379 → Default Redis port
# decode_responses=True → Convert Redis bytes to Python strings
redis_client = redis.Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)


# Name of the Redis Stream (like Kafka topic)
STREAM = "order_events"

# Consumer group name
# Ensures messages are processed only once
GROUP = "payment_group"

# Unique name for this consumer instance
# Useful when scaling multiple payment workers
CONSUMER = "payment_1"


# Create the consumer group if it does not already exist
# id="0" → Start reading from the beginning of the stream
# mkstream=True → Automatically create stream if it does not exist
try:
    redis_client.xgroup_create(
        STREAM,
        GROUP,
        id="0",
        mkstream=True
    )
except Exception:
    # Ignore error if consumer group already exists
    pass


# Log message to confirm payment consumer has started
print("Payment Service started")


# Infinite loop so the service keeps running forever
while True:

    # Read messages from Redis Stream using consumer group
    messages = redis_client.xreadgroup(
        GROUP,              # Consumer group name
        CONSUMER,           # Consumer name
        {STREAM: ">"},      # ">" means read ONLY new messages
        block=5000          # Block for 5 seconds if no message
    )

    # Loop through returned streams and events
    for _, events in messages:

        # Loop through each event in the stream
        for event_id, data in events:

            # Check event type
            # Allows handling multiple event types in future
            if data["event"] == "OrderCreated":

                # Create a payment record in payment_service database
                Payment.objects.create(
                    order_id=data["order_id"],  # Link payment to order
                    amount=data["amount"],      # Amount to be paid
                    status="PAID"               # Payment status
                )

                # Log successful payment creation
                print(
                    "Payment created for order",
                    data["order_id"]
                )

            # Acknowledge the message
            # Tells Redis that this event is successfully processed
            redis_client.xack(
                STREAM,     # Stream name
                GROUP,      # Consumer group
                event_id    # Event ID to acknowledge
            )
