from fastapi import FastAPI

app = FastAPI()

# 1. Hello World API
@app.get("/")
def home():
    return {"message": "Hello World"}


# 2. Addition API
@app.get("/addition")
def addition(a: float, b: float):
    return {
        "a": a,
        "b": b,
        "result": a + b
    }


# 3. Prime Number API
@app.get("/prime/{num}")
def check_prime(num: int):

    if num <= 1:
        return {"number": num, "result": "Not Prime"}

    for i in range(2, num):
        if num % i == 0:
            return {"number": num, "result": "Not Prime"}

    return {"number": num, "result": "Prime"}


# 4. Temperature Converter API
@app.get("/celsius-to-fahrenheit")
def celsius_to_fahrenheit(celsius: float):

    fahrenheit = (celsius * 9 / 5) + 32

    return {
        "celsius": celsius,
        "fahrenheit": fahrenheit
    }


# 5. Word Count API
@app.get("/word-count")
def word_count(text: str):

    words = text.split()

    return {
        "text": text,
        "word_count": len(words)
    }


# 6. Even or Odd API
@app.get("/even-odd/{num}")
def even_odd(num: int):

    if num % 2 == 0:
        result = "Even"
    else:
        result = "Odd"

    return {
        "number": num,
        "result": result
    }
