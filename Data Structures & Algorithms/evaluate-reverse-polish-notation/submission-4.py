class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        eval_stack = []
        operations = ["+", "-", "*", "/"]
        # i = 0
        while len(tokens) > 0:
            # print(eval_stack)
            token = tokens[0]
            tokens = tokens[1:]
            
            if token in operations:
                # print(token)
                operation = token
                second = eval_stack.pop()
                first = eval_stack.pop()
                if operation == "+":
                    
                    total = first+second
                elif operation == "-":
                    total = first-second
                elif operation == "*":
                    total = first * second
                else:
                    total = int(first / second)
                eval_stack.append(total)
            else:
                eval_stack.append(int(token))
            # i += 1 



        return eval_stack[0]