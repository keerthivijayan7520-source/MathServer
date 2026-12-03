# Ex.05 Design a Website for Server Side Processing
## Date:

## AIM:
 To design a website to calculate the power of a lamp filament in an incandescent bulb in the server side. 


## FORMULA:
P = I<sup>2</sup>R
<br> P --> Power (in watts)
<br> I --> Intensity
<br> R --> Resistance

## DESIGN STEPS:

### Step 1:
Clone the repository from GitHub.

### Step 2:
Create Django Admin project.

### Step 3:
Create a New App under the Django Admin project.

### Step 4:
Create python programs for views and urls to perform server side processing.

### Step 5:
Create a HTML file to implement form based input and output.

### Step 6:
Publish the website in the given URL.

# DJANGO – SURFACE AREA CALCULATOR

## 1. PROGRAM

The program is developed using Python and Django. It accepts the radius and height of a cylinder from the user and calculates its Total Surface Area.

**Formula:**

TSA = 2πr(h + r)

**Python Code – views.py**

```python
from django.shortcuts import render

def home(request):
    result = None

    if request.method == "POST":
        r = float(request.POST['radius'])
        h = float(request.POST['height'])

        result = 2 * 3.14 * r * h + 2 * 3.14 * r * r

    return render(request, 'mathapp/math.html',
                  {'result': result})
```

## 2. SERVER SIDE PROCESSING
![alt text](image-1.png)

## 3. HOMEPAGE

![alt text](image-2.png)


## RESULT:
The program for performing server side processing is completed successfully.
