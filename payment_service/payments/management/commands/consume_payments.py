from django.core.management.base import BaseCommand
import redis
from payments.models import Payment

class Command(BaseCommand):
    help = "Consume order events and create payments"

    def handle(self, *args, **kwargs):
        redis_client = redis.Redis(
            host="localhost",
            port=6379,
            decode_responses=True
        )

        STREAM = "order_events"
        GROUP = "payment_group"
        CONSUMER = "payment_1"

        try:
            redis_client.xgroup_create(
                STREAM,
                GROUP,
                id="0",
                mkstream=True
            )
        except redis.exceptions.ResponseError:
            pass

        self.stdout.write(self.style.SUCCESS("Payment consumer started"))

        while True:
            messages = redis_client.xreadgroup(
                GROUP,
                CONSUMER,
                {STREAM: ">"},
                block=5000
            )

            for _, events in messages:
                for event_id, data in events:
                    if data["event"] == "OrderCreated":
                        Payment.objects.create(
                            order_id=data["order_id"],
                            amount=data["amount"],
                            status="PAID"
                        )
                        self.stdout.write(
                            self.style.SUCCESS(
                                f"Payment created for order {data['order_id']}"
                            )
                        )

                    redis_client.xack(STREAM, GROUP, event_id)
