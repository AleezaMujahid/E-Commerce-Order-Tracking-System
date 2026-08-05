# Phases — Build Roadmap

Each phase builds on the last. We don't move to the next phase until the current one is understood and working.

## Phase 1 — Project Setup
- [x] `startproject` + `startapp shop`
- [ ] Register `shop` in `INSTALLED_APPS`

## Phase 2 — Models (field types & options)
- [ ] `Product` model (name, price, stock, description)
- [ ] `Order` model (customer, status, created_at)
- [ ] `OrderItem` model (order, product, quantity)

## Phase 3 — Migrations
- [ ] `makemigrations` + `migrate`
- [ ] Understand what a migration file actually contains

## Phase 4 — Admin (basic) + Users
- [ ] Register all 3 models in admin (plain version first)
- [ ] Create a superuser, explore Django's built-in User model

## Phase 5 — Custom Model Methods
- [ ] `Product.is_in_stock()`, `Product.stock_status()`
- [ ] `Order.total_price()`

## Phase 6 — URLs
- [ ] Product list, product detail, order detail URL patterns

## Phase 7 — Views (Class-Based Views)
- [ ] `ProductListView`, `ProductDetailView`, `OrderDetailView`

## Phase 8 — Templates + Inheritance
- [ ] `base.html` with shared layout
- [ ] Child templates for product list/detail, order detail

## Phase 9 — Dynamic Templates (custom tags)
- [ ] `stock_status` inclusion_tag (badge: In Stock/Low Stock/Out of Stock)

## Phase 10 — Conditional Rendering
- [ ] Show "Add to Cart" only if `is_in_stock()` is True
- [ ] Show empty-state message if no orders/products exist

## Phase 11 — Admin Customization (advanced)
- [ ] `list_display`, `list_filter`, `search_fields` on Product/Order
- [ ] `OrderItem` as an inline inside `Order`'s admin page
- [ ] `list_display` showing `total_price` on Order admin

## Status Legend
`[x]` = done · `[ ]` = not started yet — update this file as we progress
