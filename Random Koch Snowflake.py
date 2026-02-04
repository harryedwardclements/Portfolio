from turtle import *
import turtle
import random as ran

turtle.speed(0)

def koch(a):
    p = ran.randint(1,1000)
    if p > 250:
        for t in [60, -120, 60, 0]:
            forward(a/3)
            left(t)
    else:
        for t in [60, -120, 60, 0]:
            forward(a/3)
            right(t)

def curve(a):
    p = ran.randint(1,1000)
    if p > 250:
        for t in [60, -120, 60, 0]:
            q = ran.randint(1,1000)
            if q > 250:
                for s in [60, -120, 60, 0]:
                    koch(a)
                    left(s)
            else:
                for s in [60, -120, 60, 0]:
                    koch(a)
                    right(s)
            left(t)
    else:
        for t in [60, -120, 60, 0]:
            q = ran.randint(1,1000)
            if q > 250:
                for s in [60, -120, 60, 0]:
                    koch(a)
                    left(s)
            else:
                for s in [60, -120, 60, 0]:
                    koch(a)
                    right(s)
            right(t)

def rand_koch(a):
    for i in [1,2,3]:
        p = ran.randint(1,1000)
        if p > 250:
            for t in [60, -120, 60, 0]:
                curve(a)
                left(t)
        else:
            for t in [60, -120, 60, 0]:
                curve(a)
                right(t)
        left(-120)
    turtle.hideturtle()

rand_koch(10)