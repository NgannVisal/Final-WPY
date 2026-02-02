from django.urls import path, include
from . import views

app_name = "core"

urlpatterns = [

    # Homepage
    path("", views.index, name="index"),

    # Products
    path("products/", views.product_list_view, name="product-list"),
    path("product/<pid>/", views.product_detail_view, name="product-detail"),

    # Categories
    path("category/", views.category_list_view, name="category-list"),
    path("category/<cid>/", views.category_product_list__view, name="category-product-list"),

    # Vendors
    path("vendors/", views.vendor_list_view, name="vendor-list"),
    path("vendor/<vid>/", views.vendor_detail_view, name="vendor-detail"),

    # Tags & Search
    path("products/tag/<slug:tag_slug>/", views.tag_list, name="tags"),
    path("search/", views.search_view, name="search"),
    path("filter-products/", views.filter_product, name="filter-product"),

    # Reviews & Contact
    path("ajax-add-review/<int:pid>/", views.ajax_add_review, name="ajax-add-review"),
    path("contact/", views.contact, name="contact"),
    path("ajax-contact-form/", views.ajax_contact_form, name="ajax-contact-form"),

    # Cart
    path("add-to-cart/", views.add_to_cart, name="add-to-cart"),
    path("cart/", views.cart_view, name="cart"),
    path("delete-from-cart/", views.delete_item_from_cart, name="delete-from-cart"),
    path("update-cart/", views.update_cart, name="update-cart"),

    # Wishlist
    path("wishlist/", views.wishlist_view, name="wishlist"),
    path("add-to-wishlist/", views.add_to_wishlist, name="add-to-wishlist"),
    path("remove-from-wishlist/", views.remove_wishlist, name="remove-from-wishlist"),

    # Checkout & Payment
    path("api/create_checkout_session/<oid>/", views.create_checkout_session, name="api_checkout_session"),
    path("save_checkout_info/", views.save_checkout_info, name="save_checkout_info"),
    path("checkout/<oid>/", views.checkout, name="checkout"),
    path("payment-completed/<oid>/", views.payment_completed_view, name="payment-completed"),
    path("payment-failed/", views.payment_failed_view, name="payment-failed"),

    # Dashboard & Orders
    path("dashboard/", views.customer_dashboard, name="dashboard"),
    path("dashboard/order/<int:id>/", views.order_detail, name="order-detail"),
    path("make-default-address/", views.make_address_default, name="make-default-address"),

    # Static Pages
    path("about_us/", views.about_us, name="about_us"),
    path("purchase_guide/", views.purchase_guide, name="purchase_guide"),
    path("privacy_policy/", views.privacy_policy, name="privacy_policy"),
    path("terms_of_service/", views.terms_of_service, name="terms_of_service"),

    # PayPal
    path("paypal/", include("paypal.standard.ipn.urls")),
]
