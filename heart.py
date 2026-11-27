import turtle
import math

screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Я люблю тебя на всех языках")
screen.setup(width=800, height=700)

pen = turtle.Turtle()
pen.hideturtle()
pen.speed(0)
pen.penup()

phrases = [
    "Я люблю тебя", "I love you", "Je t'aime", "Te amo", "Ich liebe dich",
    "Ti amo", "愛してる", "사랑해", "我爱你", "Seni seviyorum",
    "Kocham Cię", "Eu te amo", "Jag älskar dig", "Ik hou van jou", "Te iubesc",
    "Miluji tě", "Szeretlek", "Σ'αγαπώ", "Мен сені сүйемін", "Волим те"
]

# Рисуем контур сердца из слов
total_steps = 40
for i in range(total_steps):
    t = (2 * math.pi * i) / total_steps
    x = 16 * (math.sin(t) ** 3)
    y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
    
    pen.goto(x * 16, y * 16)
    pen.color("#ff4d79")
    pen.write(phrases[i % len(phrases)], align="center", font=("Arial", 10, "bold"))

# Центральная надпись
pen.goto(0, -10)
pen.color("white")
pen.write("Я люблю тебя ❤️", align="center", font=("Arial", 22, "bold"))

turtle.done()