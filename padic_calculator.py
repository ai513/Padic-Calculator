class PAdic:
    def __init__(self, value, p=5, precision=10):
        if p <= 1:
            raise ValueError("Base p must be a prime number > 1")
        self.p = p
        self.precision = precision
        self.digits = self._to_padic(value)

    def _to_padic(self, n):
        digits = []
        n = int(n)
        for _ in range(self.precision):
            digits.append(n % self.p)
            n //= self.p
        return digits

    def _normalize(self):
        self.digits = [d % self.p for d in self.digits]

    def to_int(self):
        value = 0
        for i, d in enumerate(self.digits):
            value += d * (self.p ** i)
        return value

    def __str__(self):
        return f"{self.digits} (base {self.p}) ≈ {self.to_int()}"

    def __add__(self, other):
        result = [(a + b) % self.p for a, b in zip(self.digits, other.digits)]
        return PAdic.from_digits(result, self.p, self.precision)

    def __sub__(self, other):
        result = [(a - b) % self.p for a, b in zip(self.digits, other.digits)]
        return PAdic.from_digits(result, self.p, self.precision)

    def __mul__(self, other):
        result = [0] * self.precision
        for i in range(self.precision):
            for j in range(self.precision - i):
                result[i+j] = (result[i+j] + self.digits[i] * other.digits[j]) % self.p
        return PAdic.from_digits(result, self.p, self.precision)

    def __truediv__(self, other):
        # Division using modular inverse of the first nonzero digit
        inv_digits = []
        for d in other.digits:
            if d != 0:
                inv = pow(d, -1, self.p)
                inv_digits.append(inv)
            else:
                inv_digits.append(0)
        inv_other = PAdic.from_digits(inv_digits, self.p, self.precision)
        return self * inv_other

    @classmethod
    def from_digits(cls, digits, p, precision):
        obj = cls(0, p, precision)
        obj.digits = digits[:precision]
        return obj


def main():
    p = int(input("Enter prime base p: "))
    precision = int(input("Enter precision: "))

    while True:
        expr = input("Enter expression (or 'quit'): ").strip()
        if expr.lower() in ["quit", "exit"]:
            break

        try:
            # Parse expression like: 7 + 3
            parts = expr.split()
            if len(parts) != 3:
                print("Invalid input. Use format: a + b")
                continue

            a_val, op, b_val = parts
            a = PAdic(int(a_val), p, precision)
            b = PAdic(int(b_val), p, precision)

            if op == "+":
                result = a + b
            elif op == "-":
                result = a - b
            elif op == "*":
                result = a * b
            elif op == "/":
                result = a / b
            else:
                print("Unknown operator. Use +, -, *, /")
                continue

            print("Result:", result)
        except Exception as e:
            print("Error:", e)


if __name__ == "__main__":
    main()
