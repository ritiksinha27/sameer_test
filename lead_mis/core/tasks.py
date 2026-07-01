from celery import shared_task


@shared_task
def print_message():
    print("=" * 50)
    print("HELLO FROM CELERY WORKER")
    print("=" * 50)

    return "Success"