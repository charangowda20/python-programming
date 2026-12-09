import logging

# Configure logging
logging.basicConfig(
    filename="app.log",
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)

# Write messages into the log file
logging.info("Program started")
logging.info("User logged in")
logging.warning("This is a warning message")
logging.error("This is an error message")

print("Log file created successfully!")
