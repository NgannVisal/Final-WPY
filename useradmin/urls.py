from django.urls import path
from useradmin import views

app_name = "useradmin"

urlpatterns = [
    path("", views.dashboard, name="dashboard"),

    # Products
    path("products/", views.products, name="products"),
    path("add-products/", views.add_product, name="add_product"),
    path("edit-products/<int:pid>/", views.edit_product, name="edit_product"),
    path("delete-products/<int:pid>/", views.delete_product, name="delete_product"),

    # Orders
    path("orders/", views.orders, name="orders"),
    path("order-detail/<int:id>/", views.order_detail, name="order_detail"),
    path("change-order-status/<int:oid>/", views.change_order_status, name="change_order_status"),

    # Shop
    path("shop-page/", views.shop_page, name="shop_page"),

    # Reviews
    path("reviews/", views.reviews, name="reviews"),

    # User settings
    path("settings/", views.settings_view, name="settings"),
    path("change-password/", views.change_password, name="change_password"),
    path("edit-profile/", views.edit_profile, name="edit_profile"),

    # Wallet & billing
    path("wallet/", views.wallet, name="wallet"),
    path("billing/", views.billing, name="billing"),

    # Help
    path("help/", views.help_center, name="help"),
]
