import math

def calculator(expression : str ) ->str:
    """ Safe-in calculator for basic arithmatic """ 
    try:

        allowed = set("123456789+-*/().% //\t") 
        if not set(expression).issubset(allowed):
            return "Error"
        result =  eval(expression, {"__builtins__":{},"math":math})
        return f"The result of {expression} is {result}"
    except Exception as e:
        return "Error"
    


                
 