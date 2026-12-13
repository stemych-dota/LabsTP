from abc import ABC, abstractmethod


class ExternalLogger:
    def logMessage(self, msg):
        print("External log: " + msg)


class Logger(ABC):
    @abstractmethod
    def log(self, message):
        pass


class LoggerAdapter(Logger):
    def __init__(self, externalLogger):
        self.externalLogger = externalLogger

    def log(self, message):
        self.externalLogger.logMessage(message)


externalLogger = ExternalLogger()
logger = LoggerAdapter(externalLogger)

logger.log("This is a test message.")