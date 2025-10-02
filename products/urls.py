from django.urls import path
from . import views
from .views import catalog, product_detail, favorite_toggle, favorites_list

urlpatterns = [
    path("favorites/", views.favorites_list, name="favorites_list"),
    path("favorite/<int:product_id>/", views.favorite_toggle, name="toggle_favorite"),
    path("<int:pk>/", views.product_detail, name="product_detail"),
    path("catalog/", views.catalog, name="catalog"),
    path("basket/add/<int:product_id>/", views.add_to_basket, name="add_to_basket"),
    path("basket/remove/<int:item_id>/", views.remove_from_basket, name="remove_from_basket"),
    path("basket/", views.basket_view, name="basket"),
    path("about/", views.about_us, name="about_us"),
    path("signup/", views.signup_view, name="signup"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("profile/", views.profile_view, name="profile"),

]
