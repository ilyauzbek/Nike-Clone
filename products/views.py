from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Product, Category, Basket
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, authenticate, logout
from django.shortcuts import render, redirect


def main_index(request):
    products = Product.objects.all()[:6]
    return render(request, "main_index.html", {"products": products})


def product_list(request):
    products = Product.objects.all()
    return render(request, "product_list.html", {"products": products})


def catalog(request):
    category_id = request.GET.get("category")
    categories = Category.objects.all()
    products = Product.objects.all()

    if category_id:
        products = products.filter(category_id=category_id)

    favorite_ids = []
    if request.user.is_authenticated:
        favorite_ids = list(
            request.user.favorite_products.values_list("id", flat=True)
        )

    return render(
        request,
        "catalog.html",
        {
            "products": products,
            "categories": categories,
            "current_category": int(category_id) if category_id else 0,
            "favorite_ids": favorite_ids,
        },
    )


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, "product.html", {"product": product})



def category_detail(request, pk):
    category = get_object_or_404(Category, pk=pk)
    subcategories = category.subcategories.all()
    products = Product.objects.filter(category=category)
    return render(
        request,
        'categories/detail.html',
        {'category': category,
         'subcategories': subcategories,
         'products': products}
    )


@login_required
def favorite_toggle(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    if request.user in product.favorites.all():
        product.favorites.remove(request.user)
    else:
        product.favorites.add(request.user)

    return redirect("products:product_detail", pk=product.id)


@login_required
def favorites_list(request):
    products = request.user.favorite_products.all()
    return render(
        request,
        "favorites.html",
        {"products": products},
    )

@login_required
def basket_view(request):
    basket_items = Basket.objects.filter(user=request.user)
    total_price = basket_items.total_sum()
    total_quantity = basket_items.total_quantity()

    return render(
        request,
        "cart.html",
        {
            "basket_items": basket_items,
            "total_price": total_price,
            "total_quantity": total_quantity,
        }
    )

@login_required
def add_to_basket(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    basket_item, created = Basket.objects.get_or_create(
        user=request.user,
        product=product,
    )
    if not created:
        basket_item.quantity += 1
        basket_item.save()

    return redirect(request.META.get("HTTP_REFERER", "products:catalog"))

def about_us(request):
    return render(request, "about_us.html")


def signup_view(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else:
        form = UserCreationForm()
    return render(request, "registor.html", {"form": form})

def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("home")
    else:
        form = AuthenticationForm()
    return render(request, "login.html", {"form": form})

@login_required
def logout_view(request):
    logout(request)
    return redirect("home")

@login_required
def profile_view(request):
    favorites = request.user.favorite_products.all()
    basket_items = request.user.basket_set.all()

    return render(
        request,
        "profile.html",
        {
            "user": request.user,
            "favorites": favorites,
            "basket_items": basket_items,
        }
    )
@login_required
def remove_from_basket(request, item_id):
    if request.method == "POST":
        item = get_object_or_404(Basket, id=item_id, user=request.user)
        if item.quantity > 1:
            item.quantity -= 1
            item.save()
        else:
            item.delete()
    return redirect("products:basket")