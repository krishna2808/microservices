import redis
import requests
from .models import Order

redis_client = redis.Redis(host="localhost", port=6379, decode_responses=True)

def create_order(user_id, amount):
    # Validate user
    resp = requests.get(f"http://127.0.0.1:8001/users/{user_id}")
    if resp.status_code != 200:
        raise Exception("User not found")

    order = Order.objects.create(
        user_id=user_id,
        amount=amount
    )


    # Add (publish) a new message/event to a Redis Stream
    # Think of this like publishing a message to a Kafka topic
    redis_client.xadd(
        
        # "order_events" is the name of the Redis Stream
        # This stream holds all order-related events
        # Multiple services (payment, notification, analytics) can read from this stream
        "order_events",
        
        {
            # Type of event that occurred
            # Helps consumers decide how to handle the message
            # Example values: OrderCreated, OrderCancelled, OrderRefunded
            "event": "OrderCreated",

            # Unique ID of the order created in the Order Service database
            # Used by Payment Service to know which order to process
            "order_id": order.id,

            # ID of the user who placed the order
            # Useful for tracking, notifications, analytics, fraud checks
            "user_id": user_id,

            # Total amount to be paid for this order
            # Payment Service uses this value to create a payment record
            "amount": amount
        }
    )

    return order
