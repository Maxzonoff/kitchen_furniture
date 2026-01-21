from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from .models import Kitchen


def index(request):
    kitchens = Kitchen.objects.all()[:6]
    return render(request, "kitchen/index.html", {"kitchens": kitchens})


def catalog(request):
    kitchens = Kitchen.objects.all()
    return render(request, "kitchen/catalog.html", {"kitchens": kitchens})


def detail(request, slug):
    kitchen = get_object_or_404(Kitchen, slug=slug)
    return render(request, "kitchen/detail.html", {"kitchen": kitchen})


def cart_add(request, pk):
    if not request.session.get("cart"):
        request.session["cart"] = {}
    cart = request.session["cart"]
    cart[str(pk)] = cart.get(str(pk), 0) + 1
    request.session.save()
    return redirect("cart")


def cart(request):
    cart = request.session.get("cart", {})
    items = []
    total = 0
    for pk, qty in cart.items():
        kitchen = Kitchen.objects.get(id=pk)
        subtotal = kitchen.price * qty
        total += subtotal
        items.append({"kitchen": kitchen, "qty": qty, "subtotal": subtotal})
    return render(request, "kitchen/cart.html", {"items": items, "total": total})
