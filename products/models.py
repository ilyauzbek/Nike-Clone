from django.db import models
from django.contrib.auth.models import User
from PIL import Image
from io import BytesIO
from django.core.files import File
from django.conf import settings
from django.urls import reverse


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    icon = models.ImageField(upload_to="category_icons/", blank=True, null=True)


    def __str__(self):
        return self.name


class SubCategory(models.Model):
    name = models.CharField(max_length=100)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="subcategories")

    def __str__(self):
        return f"{self.category.name} → {self.name}"




class Product(models.Model):
    product_name = models.CharField(max_length=120)
    description = models.TextField(blank=True, null=True)
    price = models.DecimalField(max_digits=9, decimal_places=2)
    size = models.CharField(
        max_length=10,
        choices=[
            ("XS", "XS"), ("S", "S"), ("M", "M"),
            ("L", "L"), ("XL", "XL"), ("XXL", "XXL"),
            ("35-37", "35-37"), ("37-40", "37-40"), ("41-44", "41-44"),
        ],
        default="M"
    )
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="products"
    )

    main_foto = models.ImageField(upload_to="clothes_main_images/")
    created_at = models.DateTimeField(auto_now_add=True)
    favorites = models.ManyToManyField(User, related_name="favorite_products", blank=True)

    def __str__(self):
        return f"{self.product_name} ({self.category.name})"



# class ProductImage(models.Model):
#     product = models.ForeignKey(Product, related_name="images", on_delete=models.CASCADE)
#     image = models.ImageField(upload_to="clothes_images/")
#     image_mini = models.ImageField(upload_to="clothes_images/mini/", blank=True)
#
#     def __str__(self):
#         return f"{self.product.product_name} Image"
#
#     def save(self, *args, **kwargs):
#         super().save(*args, **kwargs)
#
#
#         if self.image and not self.image_mini:
#             img = Image.open(self.image)
#             img = img.resize((150, 150))
#
#             img_io = BytesIO()
#             img.save(img_io, format="PNG", quality=90)
#             img_file = File(img_io, name=self.image.name)
#
#             self.image_mini.save(f"mini_{self.image.name}", img_file, save=False)
#         super().save(*args, **kwargs)



# class ProductColor(models.Model):
#     product = models.ForeignKey(Product, related_name="colors", on_delete=models.CASCADE)
#     color = models.CharField(max_length=30)
#     icon = models.ImageField(upload_to="clothes_colors/")
#
#     def __str__(self):
#         return f"{self.product.product_name} - {self.color}"



class BasketQuerySet(models.QuerySet):
    def total_sum(self):
        return sum(basket.sum() for basket in self)

    def total_quantity(self):
        return sum(basket.quantity for basket in self)


class Basket(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    created_timestamp = models.DateTimeField(auto_now_add=True)

    product_name = models.CharField(max_length=120)
    price = models.DecimalField(max_digits=9, decimal_places=2)
    size = models.CharField(max_length=10, default="M")
    main_foto = models.ImageField(upload_to="clothes_main_images")

    objects = BasketQuerySet.as_manager()

    def __str__(self):
        return f"Корзина {self.user.username} | {self.product.product_name}"

    def save(self, *args, **kwargs):
        self.product_name = self.product.product_name
        self.price = self.product.price
        self.size = self.product.size
        self.main_foto = self.product.main_foto
        super().save(*args, **kwargs)

    def sum(self):
        return self.price * self.quantity



# class Messages(models.Model):
#     name = models.CharField(max_length=70)
#     email = models.EmailField()
#     message = models.TextField()
#
#     def __str__(self):
#         return f"Message from {self.name}"

