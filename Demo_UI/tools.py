import ast
import operator
from dataclasses import dataclass
from datetime import datetime
from typing import Dict

@dataclass
class ToolEvent:
    name:str
    input:str
    ok:bool
    output:str

@dataclass
class ToolResult:
    ok:bool
    content:str
    event:ToolEvent

class FactScore:
    def __init__(self) ->None:
        self._facts:Dict[str,str]={}

    def rememner(self, key:str, value:str)->ToolResult:
        k = key.strip().lower()
        v = value.strip()
        self._facts[k] = v
        evt =ToolEvent("facts.remember", f"{k}={v}", True, "Saved.")
        return ToolResult(True, "Noted.", evt)

    def recall(self, key:str)->ToolResult:
        k = key.strip().lower()
        if k not in self._facts:
            evt = ToolEvent("fact.recall", k, False, "Not found")
            return ToolResult(False, "I don't have that saved info", evt)
        v= self._facts[k]
        evt = ToolEvent("fact.recall", k, True, v)
        return ToolResult(True, v, evt)

    _ALLOWED = {
        ast.Add: operator.add, ast.Sub: operator.sub,
        ast.Mult: operator.mul , ast.Div: operator.truediv,
        ast.Pow: operator.pow, ast.USub:operator.neg,
        ast.mod: operator.mod , ast.FloorDiv:operator.floordiv
    }

    def _eval(node: ast.AST)->float:
        if (isinstance(node, ast.Constant)):
            if isinstance(node.value, (int, float)):
                return float(node.value)
        if isinstance(node, ast.BinOp):
            op = type(node.op)
            if op not in _ALLPWED:
                raise ValueError("Operator not found")
            return _ALLOWED[op](_eval(node.left), _eval(node.right))

        if isinstance(node, ast.UnaryOp):
            op = type(node.op)
            if op not in _ALLOWED:
                raise ValueError("No operator found")
            return _ALLOWED[op](_eval(node.operand))
        raise ValueError("Invalid expression")

    def calculator(expr:str)-> ToolResult:
        try:
            value = _eval(ast.parse(expr, mode="eval").body)
            out =str(value)
            evt =ToolEvent("calculator", expr, True, out)
            return ToolResult(True, out, evt)
        except Exception as e:
            evt = ToolEvent("calculator", expr, False, str(e))
            return ToolResult(False, "Sorry I cound't compute")

    def clock(_: str="") ->ToolResult:
        now =datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        evt =ToolEvent("clock","", True, now)
        return ToolResult(True, now, evt)

