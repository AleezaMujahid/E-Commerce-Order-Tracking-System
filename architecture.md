# Architecture — Small E-commerce Order Tracker

## Tech Stack
- **Backend:** Django (latest stable, 6.0.x)
- **Database:** SQLite (default, fine for learning/small project)
- **Templates:** Django Template Language (server-rendered, no separate frontend framework for this project)
- **Admin:** Django built-in admin, customized

## Project Structure
```
ecommerce_tracker/          <- project container (settings, root urls)
│
├── ecommerce_tracker/
│   ├── settings.py
│   └── urls.py              <- root URLconf, includes shop.urls
│
└── shop/                    <- our single app (module)
    ├── models.py             <- Product, Order, OrderItem
    ├── admin.py              <- ModelAdmin customizations
    ├── views.py              <- Class-Based Views
    ├── urls.py                <- app-level URLconf
    ├── templatetags/
    │   └── shop_tags.py       <- custom filters/tags (stock badge, etc.)
    └── templates/
        └── shop/
            ├── base.html
            ├── product_list.html
            ├── product_detail.html
            └── order_detail.html
```

## How Requests Flow (big picture)
1. Browser requests a URL (e.g. `/products/`)
2. Root `urls.py` sends it to `shop/urls.py`
3. `shop/urls.py` matches it to a view (e.g. `ProductListView`)
4. View fetches data via models (`Product.objects...`)
5. View passes data to a template
6. Template (using inheritance + custom tags) renders the final HTML
7. Response goes back to the browser

## Models Relationship (high-level)
- `Product` — standalone, holds price + stock
- `Order` — belongs to a customer (User), has a status
- `OrderItem` — links an `Order` to a `Product`, with a quantity (this is the "join" between Order and Product — an order can have many products, a product can be in many orders)

## Why this structure
Keeping everything in one `shop` app is intentional for this learning project — in a bigger real system, `products`, `orders`, and `accounts` might be separate apps. We're keeping it simple since the focus is on concepts, not scale.
