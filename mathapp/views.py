
from django.shortcuts import render


def surfacearea(request):
    context = {
        'area': 0,
        'r': 0,
        'h': 0
    }

    if request.method == 'POST':
        print("POST method is used")

        r = request.POST.get('radius', '0')
        h = request.POST.get('height', '0')

        print('radius =', r)
        print('height =', h)

        area = 2 * 3.14 * float(r) * float(h) + 2 * 3.14 * float(r) * float(r)

        context['area'] = area
        context['r'] = r
        context['h'] = h

        print('Area =', area)

    return render(request, 'mathapp/math.html', context)

