# PRD — Small E-commerce Order Tracker

## 1. Problem Statement
Small online sellers need a simple way to track products, stock levels, and customer orders — without the overhead of a full e-commerce platform. This project solves that with a lightweight Django app.

## 2. Who Uses This
- **Customer** — browses products, adds items to an order, views order status
- **Admin/Staff** — manages product inventory, updates stock, views/manages all orders

## 3. Core Features (v1 scope)
- View list of products with stock status (In Stock / Low Stock / Out of Stock)
- View product detail page
- Place an order containing multiple products (OrderItems)
- View order history with total price calculated automatically
- Admin can manage products, orders, and see order items inline
- Admin can filter/search orders and products

## 4. Out of Scope (for now)
- Payment gateway integration
- User registration/signup flow (we'll use Django's built-in User/admin for now)
- Shipping/delivery tracking

## 5. Success Criteria
- A customer can see accurate, real-time stock status before ordering
- An admin can see total order value without manually calculating it
- Adding a new product or order requires no code changes — just admin panel usage

## 6. Key User Stories
- *As a customer*, I want to see if a product is in stock before I try to order it, so I don't order something unavailable.
- *As a customer*, I want to see the total price of my order automatically, so I don't have to calculate it myself.
- *As an admin*, I want to see all items in an order on one page, so I don't have to click through multiple pages.
- *As an admin*, I want to filter orders by status, so I can quickly find pending ones.
