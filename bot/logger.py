import logging
import os

def setup_logger():
    # Ensure logs directory exists
    if not os.path.exists("logs"):
        os.makedirs("logs")

    logging.basicConfig(
        filename="log/bot.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )

    return logging.getLogger()
