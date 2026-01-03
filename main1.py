import turtle  

a = 1  
b = 0  

turtle.bgcolor("black")  
turtle.speed(0)
turtle.pencolor("green")  
turtle.penup()  
turtle.goto(0, 180)  
turtle.pendown()  

while b < 180:  
  turtle.forward(a)  
  turtle.right(b)  
  a += 3  
  b += 1  

turtle.exitonclick()  