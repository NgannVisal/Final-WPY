from django.shortcuts import render, redirect
from django.db.models import Sum
from django.views.decorators.csrf import csrf_exempt
from django.contrib import messages
from django.contrib.auth.hashers import check_password
import datetime

from core.models import (
    CartOrder,
    CartOrderProducts,
    Product,
    Category,
    ProductReview,
)

from userauths.models import Profile, User
from useradmin.forms import AddProductForm
from useradmin.decorators import admin_required


@admin_required
def edit_profile(request):
    return render(request, "useradmin/edit_profile.html")


@admin_required
def settings_view(request):
    return render(request, "useradmin/settings.html")


@admin_required
def wallet(request):
    return render(request, "useradmin/wallet.html")


@admin_required
def billing(request):
    return render(request, "useradmin/billing.html")


@admin_required
def help_center(request):
    return render(request, "useradmin/help.html")


@admin_required
def dashboard(request):
    revenue = CartOrder.objects.aggregate(price=Sum("price"))
    total_orders_count = CartOrder.objects.count()
    all_products = Product.objects.all()
    all_categories = Category.objects.all()
    new_customers = User.objects.all().order_by("-id")[:6]
    latest_orders = CartOrder.objects.all()

    this_month = datetime.datetime.now().month
    monthly_revenue = CartOrder.objects.filter(
        order_date__month=this_month
    ).aggregate(price=Sum("price"))

    context = {
        "monthly_revenue": monthly_revenue,
        "revenue": revenue,
        "all_products": all_products,
        "all_categories": all_categories,
        "new_customers": new_customers,
        "latest_orders": latest_orders,
        "total_orders_count": total_orders_count,
    }
    return render(request, "useradmin/dashboard.html", context)


@admin_required
def products(request):
    all_products = Product.objects.all()
    all_categories = Category.objects.all()

    return render(
        request,
        "useradmin/products.html",
        {
            "all_products": all_products,
            "all_categories": all_categories,
        },
    )


# ✅ FIXED ADD PRODUCT
@admin_required
def add_product(request):
    all_categories = Category.objects.all()  # ✅ send categories to template

    if request.method == "POST":
        category_id = request.POST.get("category")

        try:
            category = Category.objects.get(id=category_id)
        except Category.DoesNotExist:
            messages.error(request, "Invalid category selected")
            return redirect("useradmin:add_product")

        Product.objects.create(
            user=request.user,
            title=request.POST.get("title"),
            description=request.POST.get("description"),
            price=request.POST.get("price"),
            old_price=request.POST.get("old_price") or 0,
             stock_count=request.POST.get("stock"),  # ✅ FIXED
            type=request.POST.get("type"),
            life=request.POST.get("life"),
            mfd=request.POST.get("mfd") or None,
            digital=True if request.POST.get("digital") else False,
            category=category,
            image=request.FILES.get("image"),
        )

        messages.success(request, "Product added successfully")
        return redirect("useradmin:products")

    return render(
        request,
        "useradmin/add-products.html",
        {"all_categories": all_categories},
    )


@admin_required
def edit_product(request, pid):
    product = Product.objects.get(id=pid)

    if request.method == "POST":
        form = AddProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, "Product updated successfully")
            return redirect("useradmin:products")
    else:
        form = AddProductForm(instance=product)

    return render(
        request,
        "useradmin/edit-products.html",
        {"form": form, "product": product},
    )


@admin_required
def delete_product(request, pid):
    Product.objects.filter(id=pid).delete()
    messages.success(request, "Product deleted successfully")
    return redirect("useradmin:products")


@admin_required
def orders(request):
    orders = CartOrder.objects.all()
    return render(request, "useradmin/orders.html", {"orders": orders})


@admin_required
def order_detail(request, id):
    order = CartOrder.objects.get(id=id)
    order_items = CartOrderProducts.objects.filter(order=order)

    return render(
        request,
        "useradmin/order_detail.html",
        {"order": order, "order_items": order_items},
    )


@admin_required
@csrf_exempt
def change_order_status(request, oid):
    order = CartOrder.objects.get(oid=oid)

    if request.method == "POST":
        status = request.POST.get("status")
        order.product_status = status
        order.save()
        messages.success(request, f"Order status changed to {status}")

    return redirect("useradmin:order_detail", order.id)


@admin_required
def shop_page(request):
    products = Product.objects.filter(user=request.user)
    revenue = CartOrder.objects.filter(
        paid_status=True
    ).aggregate(price=Sum("price"))
    total_sales = CartOrderProducts.objects.filter(
        order__paid_status=True
    ).aggregate(qty=Sum("qty"))

    return render(
        request,
        "useradmin/shop_page.html",
        {
            "products": products,
            "revenue": revenue,
            "total_sales": total_sales,
        },
    )


@admin_required
def reviews(request):
    reviews = ProductReview.objects.all()
    return render(request, "useradmin/reviews.html", {"reviews": reviews})


@admin_required
def settings(request):
    profile = Profile.objects.get(user=request.user)

    if request.method == "POST":
        image = request.FILES.get("image")
        profile.full_name = request.POST.get("full_name")
        profile.phone = request.POST.get("phone")
        profile.bio = request.POST.get("bio")
        profile.address = request.POST.get("address")
        profile.country = request.POST.get("country")

        if image:
            profile.image = image

        profile.save()
        messages.success(request, "Profile Updated Successfully")
        return redirect("useradmin:settings")

    return render(request, "useradmin/settings.html", {"profile": profile})


@admin_required
def change_password(request):
    user = request.user

    if request.method == "POST":
        old_password = request.POST.get("old_password")
        new_password = request.POST.get("new_password")
        confirm_new_password = request.POST.get("confirm_new_password")

        if new_password != confirm_new_password:
            messages.error(request, "Passwords do not match")
            return redirect("useradmin:change_password")

        if check_password(old_password, user.password):
            user.set_password(new_password)
            user.save()
            messages.success(request, "Password Changed Successfully")
        else:
            messages.error(request, "Old password is not correct")

        return redirect("useradmin:change_password")

    return render(request, "useradmin/change_password.html")
