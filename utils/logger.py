import logging
import os
from datetime import datetime

# Create logs folder if it doesn't exist
LOG_DIR = "logs"
os.makedirs(LOG_DIR, exist_ok=True)

# Log file name with timestamp
log_file = os.path.join(
    LOG_DIR, f"automation_{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.log"
)

# Logging configuration
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    handlers=[
        logging.FileHandler(log_file),
        logging.StreamHandler()
    ]
)

# Export ONE logger for the whole framework
logger = logging.getLogger("UI-Automation")
