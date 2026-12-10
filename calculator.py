# SCCM4910 lab project - a four-operation calculator

def add(a,b):
	return a+b

def subtract(a,b):
	return a-b

def multiply(a,b):
	return a*b

def divide(a,b):
	return a/b

def modulus(a,b):
	if a>=0 and b>0:
		return a%b
	return "Error"

def circleArea(r):
	if r>=0:
		return 3.1415 * r * r
	return "Error"

def main():

	print("=== Calculator program ===")
	while True:
		a=float(input("\nFirst number: "))
		operator=input("Operator (+ - * /): ")
		b=float(input("Second number: "))

		if operator=="+":
			print(f"{a} + {b} = {add(a,b)}")
		elif operator=="-":
			print(f"{a} - {b} = {subtract(a,b)}")
		elif operator=="*":
			print(f"{a} * {b} = {multiply(a,b)}")
		elif operator=="/":
			print(f"{a} / {b} = {divide(a,b)}")
		else:
			print(f"Unknown operator: \"{operator}\"")

		choice=input("type y to continue, and x to quit: ").lower()
		if choice=="x":
			break

if __name__ == "__main__":
	main()
							
