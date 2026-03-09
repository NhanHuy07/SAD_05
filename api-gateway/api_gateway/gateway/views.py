from django.http import HttpResponse
from django.shortcuts import render

from django.shortcuts import render
import requests

BOOK_SERVICE_URL = "http://book-service:8000"

def book_list(request):
    # r = requests.get(f"{BOOK_SERVICE_URL}/books/")
    # return HttpResponse(r.text)
    # return render(request, "books.html", {"books": r.json()})
    r = requests.get(f"{BOOK_SERVICE_URL}/books/")

    if r.status_code != 200:
        print("Error fetching books:", r.status_code, r.text)
        return HttpResponse("Book service error")

    return HttpResponse(r.text)


CART_SERVICE_URL = "http://cart-service:8000"

def view_cart(request, customer_id):
    r = requests.get(f"{CART_SERVICE_URL}/carts/{customer_id}/")
    return render(request, "cart.html", {"items": r.json()})