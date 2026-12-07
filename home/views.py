from django.shortcuts import render
from django.db.models import Q
from products.models import Product
from shoes.models import Shoe
# Create your views here.
def home(request):
    return render(request,'home.html')

def search(request):
    query=request.GET.get('q','').strip()
    products=Product.objects.none()
    shoes=Shoe.ojects.none()

    if query:
        results=Product.objects.filter(
        Q(name__icontains=query)|
        Q(description__icontains=query)|
        Q(category__name__icontains=query)|
        Q(category__section__icontains=query)|
        Q(category__group__icontains=query)|
        Q(category__slug__icontains=query)
        ).distinct()

        shoes=Shoe.objects.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query) |
            Q(category__icontains=query) |
            Q(category__icontains=query) |
            Q(gender__icontains=query) |
            Q(gender__icontains=query),
            is_available=True
        ).distinct()

        if query.lower() in ["shoe", "shoes", "footwear"]:
             shoes=Shoe.objects.filter(is_available=True)


    return render(request,'search.html',{'query':query,'results':results})

def wishlist(request):
    return render(request,'wishlist.html')