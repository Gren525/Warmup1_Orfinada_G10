from pyscript import document 

def Add(event): 
    num1 = float(document.getElementById("num1").value)
    num2 = float(document.getElementById("num2").value)
    result =  num1 + num2 
    document.getElementById("result").innerHTML = f"The Sum of Two Numbers is: {result}" 

def Subtract(event): 
    num1 = float(document.getElementById("num1").value)
    num2 = float(document.getElementById("num2").value)
    result =  num1 - num2 
    document.getElementById("result").innerHTML = f"The Difference of Two Numbers is: {result}"

def Multiply(event): 
    num1= float(document.getElementById("num3").value)
    num2 = float(document.getElementById("num4").value)
    result2 =  num1 * num2 
    document.getElementById("result2").innerHTML = f"The Product of Two Numbers is: {result2}"

def Divide(event): 
    num1 = float(document.getElementById("num3").value)
    num2 = float(document.getElementById("num4").value)
    result2 =  num1 / num2 
    document.getElementById("result2").innerHTML = f"The Quotient of Two Numbers is: {result2}"
   