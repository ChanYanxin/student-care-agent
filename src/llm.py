from abc import ABC, abstractmethod


class BaseLLM(ABC):

    @abstractmethod
    def generate(self, messages: list[dict]) -> str:
        pass


class MockLLM(BaseLLM):

    def generate(self, messages: list[dict]) -> str:
        return "同学你好，最近考研复习进度怎么样？"