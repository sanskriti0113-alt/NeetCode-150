def evalRPN(tokens: list[str]) -> int:
        operations = {
            "+": lambda a, b: a + b,
            "-": lambda a, b: a - b,
            "*": lambda a, b: a * b,
             "/": lambda a, b: int(a / b)
        }
        stack = []

        for i in tokens:
            if i in operations:
                b = stack.pop()
                a = stack.pop()

                result = operations[i](a, b)
                stack.append(result)

            else:
                stack.append(int(i))

        return stack[-1]

print(evalRPN(tokens = ["1","2","+","3","*","4","-"]))
