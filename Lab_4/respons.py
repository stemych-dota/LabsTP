from abc import ABC, abstractmethod
from enum import Enum


class Handler(ABC):
    @abstractmethod
    def handleRequest(self, request):
        pass

    @abstractmethod
    def setNextHandler(self, nextHandler):
        pass


class ConcreteHandlerA(Handler):
    def __init__(self):
        self.nextHandler = None

    def handleRequest(self, request):
        if request.getType() == RequestType.TYPE_A:
            print("ConcreteHandlerA handled the request.")
        elif self.nextHandler is not None:
            self.nextHandler.handleRequest(request)

    def setNextHandler(self, nextHandler):
        self.nextHandler = nextHandler


class ConcreteHandlerB(Handler):
    def __init__(self):
        self.nextHandler = None

    def handleRequest(self, request):
        if request.getType() == RequestType.TYPE_B:
            print("ConcreteHandlerB handled the request.")
        elif self.nextHandler is not None:
            self.nextHandler.handleRequest(request)

    def setNextHandler(self, nextHandler):
        self.nextHandler = nextHandler


class RequestType(Enum):
    TYPE_A = 1
    TYPE_B = 2


class Request:
    def __init__(self, type):
        self.type = type

    def getType(self):
        return self.type


handlerA = ConcreteHandlerA()
handlerB = ConcreteHandlerB()

handlerA.setNextHandler(handlerB)

requestA = Request(RequestType.TYPE_A)
requestB = Request(RequestType.TYPE_B)

handlerA.handleRequest(requestA)
handlerA.handleRequest(requestB)