from fastapi import FastAPI
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
from typing import Union
from fastapi.responses import HTMLResponse

app = FastAPI(
    title="Calculator API"
description="simple calculator API that performs basic arithmetic operations.",
    version="1.0.0",
)
#pydantic model for request body    
class CalculationRequest(BaseModel):
    num: float
    b: float
    operation: str= Query(..., description="The operation to perform: add, subtract, multiply, divide")
class CalculationResponse(BaseModel):
    num1: float
    num2: float
    operation: str
    result: float
    message: str = "Calculation successful"
#routes
@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <h1>Welcome to the Calculator API</h1>
    <p>go to the <a href="/docs">docs</a> to test the calculator interactively.</p>
    """
@app.post("/calculate", response_model=CalculationResponse)
def calculate(data: CalculationRequest):
    num1 = data.num1
    num2 = data.num2
    op = data.operation.lower()

if op == "add":
        result = num1 + num2
        message = f"Result of addition: {result}"
elif op == "subtract":
        result = num1 - num2
        message = f"Result of subtraction: {result}"
elif op == "multiply":
        result = num1 * num2
        message = f"Result of multiplication: {result}"
elif op == "divide":
        if num2 == 0:
            raise HTTPException(status_code=400, detail="Division by zero is not allowed.")
        result = num1 / num2
        message = f"Result of division: {result}"
else:
        raise HTTPException(
             status_code=400, 
             detail="Invalid operation. Please use 'add', 'subtract', 'multiply', or 'divide'."
        )
return CalculationResponse(
     num1=num1,
     num2=num2, 
     operation=op,
     result=result, 
     message=message
     )
#Individual operation endpoints(optional but useful)
@app.get("/add")
def add(a: float, b: float):
    return {"result": a + b}

@app.get("/subtract")
def subtract(a: float, b: float):
    return {"result": a - b}

@app.get("/multiply")
def multiply(a: float, b: float):
    return {"result": a * b}

@app.get("/divide")
def divide(a: float, b: float):
    if b == 0:
        raise HTTPException(status_code=400, detail="Division by zero is not allowed.")
    return {"result": a / b}
calculations_history = []

app.post("/calculate")
def calculate(data: CalculationRequest):
     result = calculate(data)

     calculations_history.append(result)

     return result
app.get("/history")
def get_history():
    return{
         "total calculations": len(calculations_history),
         "history": calculations_history[-10:]
    }


