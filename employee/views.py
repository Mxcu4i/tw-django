from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.


def get_employee(request):

    employyes = [
        {"id":1,"name":"جمال محمد","sal":6000,"email":"example@mail.com","phone":"1234577777"},
        {"id":2,"name":"وليد خالد","sal":6500,"email":"example@mail.com","phone":"1234577777"},
        {"id":3,"name":"حسين طلال","sal":7000,"email":"example@mail.com","phone":"1234577777"},
        {"id":4,"name":"سعد عبدالله","sal":8000,"email":"example@mail.com","phone":"1234577777"},
        {"id":5,"name":"محمد عمر","sal":9000,"email":"example@mail.com","phone":"1234577777"},
    ]

    search = request.GET.get('search')
    action = request.GET.get('action')

  
    if search:
        filtred = []
        for s in employyes:
            if search in s["name"]:
                filtred.append(s)
        employyes = filtred

    # اعلى راتب
    if action == "max" and employyes:
        max_sal = max(s["sal"] for s in employyes)
        filtred = []
        for s in employyes:
            if s["sal"] == max_sal:
                filtred.append(s)
        employyes = filtred

    # اقل راتب
    if action == "min" and employyes:
        min_sal = min(s["sal"] for s in employyes)
        filtred = []
        for s in employyes:
            if s["sal"] == min_sal:
                filtred.append(s)
        employyes = filtred

    context = {
        'emp': employyes
    }

    return render(request, "employee.html", context)
