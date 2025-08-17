import logging
import os
import sys

def setup_logger():
    """Sets up a file-based logger with robust error handling."""
    try:
        # Ensure the logs directory exists
        if not os.path.exists('logs'):
            os.makedirs('logs')

        # Get a logger instance
        logger = logging.getLogger('ClaudeAgentLogger')
        logger.setLevel(logging.INFO)

        # Prevent handlers from being added multiple times
        if logger.hasHandlers():
            logger.handlers.clear()

        # Create a file handler which logs even debug messages
        log_file = os.path.join('logs', 'agent_activity.log')
        fh = logging.FileHandler(log_file)
        fh.setLevel(logging.INFO)

        # Create a formatter and add it to the handlers
        formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
        fh.setFormatter(formatter)

        # Add the handlers to the logger
        logger.addHandler(fh)

        return logger
    except Exception as e:
        # If logging setup fails, print to stderr and return a basic logger
        print(f"CRITICAL: Failed to set up file logger: {e}", file=sys.stderr)
        # Fallback to a null logger to prevent the application from crashing
        null_logger = logging.getLogger('NullLogger')
        null_logger.addHandler(logging.NullHandler())
        return null_logger

# Create a logger instance to be imported by other modules
log = setup_logger()
