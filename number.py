from math import gcd, lcm
from typing import Union

def get_decimal_places(number: float) -> int:
    """获取小数部分的位数"""
    s = str(number)
    if '.' in s:
        return len(s.split('.')[1])
    return 0

def num_to_frac(number: Union[int, float, "Number"]) -> "Fraction":
    """将数字转换为分数"""
    if isinstance(number, int):
        return Fraction(number, 1)
    elif isinstance(number, float):
        decimal_places = get_decimal_places(number)
        denominator = 10 ** decimal_places
        numerator = int(number * denominator)
        return Fraction(numerator, denominator).simplify()
    elif isinstance(number, Number):
        return num_to_frac(number.get_value())
    else:
        raise TypeError(f"Unsupported type for conversion: {type(number)}")

class Number:
    def __init__(self, number: Union[int, float, "Fraction", "Number"]):
        if isinstance(number, Number):
            self = number.copy()        # 复制构造函数
        elif isinstance(number, Fraction):
            self._number = number.get_value()  # 假设 Fraction 有 get_value 方法
        elif isinstance(number, (int, float)):
            self._number = number
        else:
            raise TypeError(f"Unsupported type: {type(number)}")
    
    def copy(self) -> "Number":
        return Number(self._number)
    
    def get_value(self) -> Union[int, float]:
        return self._number
    
    def __add__(self, other: Union["Number", int, float, "Fraction"]) -> "Number":
        if isinstance(other, Fraction):
            new_numerator = self._number * other.denominator + other.numerator
            return Fraction(new_numerator, other.denominator).simplify()
        elif isinstance(other, Number):
            return Number(self._number + other.get_value())
        elif isinstance(other, (int, float)):
            return Number(self._number + other)
        else:
            raise TypeError(f"Unsupported type for addition: {type(other)}")

    def __sub__(self, other: Union["Number", int, float]) -> "Number":
        if isinstance(other, Number):
            return Number(self._number - other.get_value())
        elif isinstance(other, (int, float)):
            return Number(self._number - other)
        else:
            raise TypeError(f"Unsupported type for subtraction: {type(other)}")
    
    def __mul__(self, other: Union["Number", int, float]) -> "Number":
        if isinstance(other, Number):
            return Number(self._number * other.get_value())
        elif isinstance(other, (int, float)):
            return Number(self._number * other)
        else:
            raise TypeError(f"Unsupported type for multiplication: {type(other)}")
    
    def __truediv__(self, other: Union["Number", int, float]) -> "Number":
        if isinstance(other, Number):
            if other.get_value() == 0:
                raise ZeroDivisionError("division by zero")
            return Number(self._number / other.get_value())
        elif isinstance(other, (int, float)):
            if other == 0:
                raise ZeroDivisionError("division by zero")
            return Number(self._number / other)
        else:
            raise TypeError(f"Unsupported type for division: {type(other)}")
    
    def __floordiv__(self, other: Union["Number", int, float]) -> "Number":
        if isinstance(other, Number):
            if other.get_value() == 0:
                raise ZeroDivisionError("division by zero")
            return Number(self._number // other.get_value())
        elif isinstance(other, (int, float)):
            if other == 0:
                raise ZeroDivisionError("division by zero")
            return Number(self._number // other)
        else:
            raise TypeError(f"Unsupported type for floor division: {type(other)}")
    
    def __mod__(self, other: Union["Number", int, float]) -> "Number":
        if isinstance(other, Number):
            if other.get_value() == 0:
                raise ZeroDivisionError("division by zero")
            return Number(self._number % other.get_value())
        elif isinstance(other, (int, float)):
            if other == 0:
                raise ZeroDivisionError("division by zero")
            return Number(self._number % other)
        else:
            raise TypeError(f"Unsupported type for modulus: {type(other)}")
    
    def __pow__(self, other: Union["Number", int, float]) -> "Number":
        if isinstance(other, Number):
            return Number(self._number ** other.get_value())
        elif isinstance(other, (int, float)):
            return Number(self._number ** other)
        else:
            raise TypeError(f"Unsupported type for exponentiation: {type(other)}")
    
    def __eq__(self, other: Union["Number", int, float]) -> bool:
        if isinstance(other, Number):
            return self._number == other.get_value()
        elif isinstance(other, (int, float)):
            return self._number == other
        else:
            raise TypeError(f"Unsupported type for equality check: {type(other)}")
    
    def __lt__(self, other: Union["Number", int, float]) -> bool:
        if isinstance(other, Number):
            return self._number < other.get_value()
        elif isinstance(other, (int, float)):
            return self._number < other
        else:
            raise TypeError(f"Unsupported type for less than check: {type(other)}")
    
    def __le__(self, other: Union["Number", int, float]) -> bool:
        if isinstance(other, Number):
            return self._number <= other.get_value()
        elif isinstance(other, (int, float)):
            return self._number <= other
        else:
            raise TypeError(f"Unsupported type for less than or equal check: {type(other)}")
    
    def __gt__(self, other: Union["Number", int, float]) -> bool:
        if isinstance(other, Number):
            return self._number > other.get_value()
        elif isinstance(other, (int, float)):
            return self._number > other
        else:
            raise TypeError(f"Unsupported type for greater than check: {type(other)}")
    
    def __ge__(self, other: Union["Number", int, float]) -> bool:
        if isinstance(other, Number):
            return self._number >= other.get_value()
        elif isinstance(other, (int, float)):
            return self._number >= other
        else:
            raise TypeError(f"Unsupported type for greater than or equal check: {type(other)}")
    
    def __ne__(self, other: Union["Number", int, float]) -> bool:
        if isinstance(other, Number):
            return self._number != other.get_value()
        elif isinstance(other, (int, float)):
            return self._number != other
        else:
            raise TypeError(f"Unsupported type for not equal check: {type(other)}")
    
    def __str__(self) -> str:
        return str(self._number)
    
    def __repr__(self) -> str:
        return f"{self._number}"

    def __hash__(self) -> int:
        return hash(self._number)
    
    def __bool__(self) -> bool:
        return bool(self._number)
    
    def __abs__(self) -> "Number":
        return Number(abs(self._number))
    
    def __neg__(self) -> "Number":
        return Number(-self._number)
    
    def __pos__(self) -> "Number":
        return Number(+self._number)


class Fraction(Number):
    def __init__(self, numerator: int | float, denominator: int | float):
        if denominator == 0:
            raise ZeroDivisionError("denominator cannot be zero")
        self._number = numerator / denominator  # Store as float for simplicity
        self.numerator = numerator
        self.denominator = denominator
    
    def get_value(self) -> float:
        return self._number
    
    def simplify(self) -> "Fraction":
        max_decimal_places = max(get_decimal_places(self.numerator), get_decimal_places(self.denominator))
        if max_decimal_places > 0:
            factor = 10 ** max_decimal_places
            numerator = int(self.numerator * factor)
            denominator = int(self.denominator * factor)
            common_divisor = gcd(numerator, denominator)
        else:
            common_divisor = gcd(int(self.numerator), int(self.denominator))
        simplified_numerator = self.numerator // common_divisor
        simplified_denominator = self.denominator // common_divisor
        return Fraction(int(simplified_numerator), int(simplified_denominator))
    
    def __add__(self, other: Union["Fraction", int, float, Number]) -> "Fraction":
        if isinstance(other, Fraction):
            self = self.simplify()
            common_denominator = lcm(self.denominator, other.denominator) # type: ignore
            new_numerator = (self.numerator * (common_denominator // self.denominator) +
                             other.numerator * (common_denominator // other.denominator))
            new_denominator = common_denominator
            return Fraction(new_numerator, new_denominator).simplify()
        elif isinstance(other, Number):
            return self + num_to_frac(other)
        elif isinstance(other, (int, float)):
            return Number(self._number + other) # type: ignore
        else:
            raise TypeError(f"Unsupported type for addition: {type(other)}")
    
    def __neg__(self) -> "Fraction":
        return Fraction(-self.numerator, self.denominator)
    
    def __sub__(self, other: Union["Fraction", int, float, Number]) -> "Fraction":
        if isinstance(other, (Fraction, Number)):
            return (self + (-other)).simplify()
        elif isinstance(other, (int, float)):
            return Fraction(self.numerator - other * self.denominator, self.denominator)
        else:
            raise TypeError(f"Unsupported type for subtraction: {type(other)}")
    
    def __mul__(self, other: Union["Fraction", int, float, Number]) -> "Fraction":
        if isinstance(other, Fraction):
            new_numerator = self.numerator * other.numerator
            new_denominator = self.denominator * other.denominator
            return Fraction(new_numerator, new_denominator).simplify()
        elif isinstance(other, Number):
            return Fraction(self.numerator * other.get_value(), self.denominator)
        elif isinstance(other, (int, float)):
            return Fraction(self.numerator * other, self.denominator)
        else:
            raise TypeError(f"Unsupported type for multiplication: {type(other)}")
    
    def __radd__(self, other: Union["Fraction", int, float, Number]):
        return self + other
    
    def __rsub__(self, other: Union["Fraction", int, float, Number]) -> "Fraction":
        return -self + other
    
    def __rmul__(self, other: Union["Fraction", int, float, Number]) -> "Fraction":
        return self * other

    def __truediv__(self, other: Union["Fraction", int, float, Number]) -> "Fraction":
        if isinstance(other, Fraction):
            if other.numerator == 0:
                raise ZeroDivisionError("division by zero")
            new_numerator = self.numerator * other.denominator
            new_denominator = self.denominator * other.numerator
            return Fraction(new_numerator, new_denominator).simplify()
        elif isinstance(other, Number):
            if other.get_value() == 0:
                raise ZeroDivisionError("division by zero")
            return Fraction(self.numerator, self.denominator * other.get_value()).simplify()
        elif isinstance(other, (int, float)):
            if other == 0:
                raise ZeroDivisionError("division by zero")
            return Fraction(self.numerator, self.denominator * other).simplify()
        else:
            raise TypeError(f"Unsupported type for division: {type(other)}")
    
    def __floordiv__(self, other: Union["Fraction", int, float, Number]) -> "Fraction":
        if isinstance(other, Fraction):
            if other.numerator == 0:
                raise ZeroDivisionError("division by zero")
            new_numerator = self.numerator * other.denominator
            new_denominator = self.denominator * other.numerator
            return Fraction(new_numerator // new_denominator, 1).simplify()
        elif isinstance(other, Number):
            if other.get_value() == 0:
                raise ZeroDivisionError("division by zero")
            return Fraction((self.numerator // (self.denominator * other.get_value())), 1).simplify()
        elif isinstance(other, (int, float)):
            if other == 0:
                raise ZeroDivisionError("division by zero")
            return Fraction(self.numerator // (self.denominator * other), 1).simplify()
        else:
            raise TypeError(f"Unsupported type for floor division: {type(other)}")
    
    def __mod__(self, other: Union["Fraction", int, float, Number]) -> "Fraction":
        if isinstance(other, Fraction):
            if other.numerator == 0:
                raise ZeroDivisionError("division by zero")
            new_numerator = self.numerator * other.denominator
            new_denominator = self.denominator * other.numerator
            return Fraction(new_numerator % new_denominator, self.denominator).simplify()
        elif isinstance(other, Number):
            if other.get_value() == 0:
                raise ZeroDivisionError("division by zero")
            return self - (self // other.get_value())
        elif isinstance(other, (int, float)):
            if other == 0:
                raise ZeroDivisionError("division by zero")
            return self - (self // other)
        else:
            raise TypeError(f"Unsupported type for modulus: {type(other)}")

    def __str__(self) -> str:
        return f"{self.numerator}/{self.denominator}"
    
    def __repr__(self) -> str:
        return f"{self.numerator}/{self.denominator}"

    def __hash__(self) -> int:
        return hash((self.numerator, self.denominator))

    def __bool__(self) -> bool:
        return self.numerator != 0

if __name__ == "__main__":
    # 示例用法
    n1 = Number(5)
    n2 = Number(3.2)
    f1 = Fraction(1, 2)
    f2 = Fraction(3, 4)

    print(n1 + n2)          # Number addition
    print(f1 + f2)          # Fraction addition
    print(n1 + f1)          # Number + Fraction
    print(f1 * f2)          # Fraction multiplication
    print(f1 / f2)          # Fraction division
    print(f1 - n2)          # Fraction - Number
    print(f1 == Fraction(2, 4))  # Equality check
    print(f1 < f2)          # Less than check
    print(num_to_frac(0.75))  # Convert float to Fraction
    print(num_to_frac(n2))  # Convert Number to Fraction
