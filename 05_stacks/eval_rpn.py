
class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        # TODO: Implement your O(N) stack tracking logic here
        
        stack = []
        
        for token in tokens:
            if token in ("-", "+", "/", "*", "**"):
                second_operand = stack.pop()
                first_operand = stack.pop()
                
                if token == "-":
                    result = first_operand - second_operand
                elif token == "+":
                    result = first_operand + second_operand
                elif token == "*":
                    result = first_operand * second_operand
                elif token == "**":
                    result = first_operand ** second_operand
                elif token == "/":
                    result = int(first_operand / second_operand)
                stack.append(result)
            else:
                stack.append(int(token))
        print(stack[0])
        return stack[0]

# 🧪 LOCAL TURING TEST RUNNER
if __name__ == "__main__":
    sol = Solution()
    
    # Test 1: Simple addition and multiplication
    assert sol.evalRPN(["2","1","+","3","*"]) == 9, "Failed Test 1"
    
    # Test 2: Handles truncation toward zero division
    assert sol.evalRPN(["4","13","5","/","+"]) == 6, "Failed Test 2"
    
    # Test 3: Complex negative truncation case
    assert sol.evalRPN(["10","6","9","3","+","-11","*","/","*","17","+","5","+"]) == 22, "Failed Test 3"
    
    print("✨ Spectacular! Your RPN evaluation stack cleanly passed the Turing suite.")
