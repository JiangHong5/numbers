__package__ = "propositions"

from abc import ABC, abstractmethod
from . import proposition as prop

class MathExpression(ABC):
    def __init__(self, *args, **kwargs) -> None:
        self.variables: dict[str, MathExpression] = {}
        self.init(*args, **kwargs)

    def set_variable(self, name: str, value: "MathExpression") -> None:
        self.variables[name] = value

    def get_variable(self, name: str) -> "MathExpression":
        return self.variables.get(name, MathConstant(0.0))

    @abstractmethod
    def init(self, *args, **kwargs) -> None:
        """Initialize the mathematical expression's parameters.
        This method should be overloaded.
        """
        pass

    @abstractmethod
    def evaluate(self) -> float:
        """Evaluate the mathematical expression.
        This method should be overloaded.
        """
        pass

class MathConstant(MathExpression):
    def init(self, value: float) -> None:
        self.variables['value'] = value # type: ignore
    
    def evaluate(self) -> float:
        return self.variables['value'] # type: ignore
        
        
