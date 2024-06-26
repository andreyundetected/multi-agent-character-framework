

class LLMProvider(ABC):
    @abstractmethod
    def generate(
        self,
        prompt: str,
        image: Any | None = None,
    ) -> str:
        raise NotImplementedError
