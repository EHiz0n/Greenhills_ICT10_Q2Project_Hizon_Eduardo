from pyscript import document, display

def calculate(e):
    first_name = document.getElementById("FirstName").value
    last_name = document.getElementById("LastName").value
    math = int(document.getElementById("Math").value)
    science = int(document.getElementById("Science").value)
    english = int(document.getElementById("English").value)
    history = int(document.getElementById("History").value)
    geography = int(document.getElementById("Geography").value)
    philosophy = int(document.getElementById("Philosophy").value)