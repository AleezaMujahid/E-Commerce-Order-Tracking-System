# Design — Models & Field Decisions

## Product
| Field | Type | Why this type/option |
|---|---|---|
| `name` | `CharField(max_length=200)` | Short text, has a max length |
| `price` | `DecimalField(max_digits=8, decimal_places=2)` | Money should never use FloatField — rounding errors. DecimalField is exact. |
| `stock` | `PositiveIntegerField(default=0)` | Stock can't be negative, so `PositiveIntegerField` blocks that at the database level |
| `description` | `TextField(blank=True)` | Long text, optional (blank=True means it's not required in forms) |

## Order
| Field | Type | Why |
|---|---|---|
| `customer` | `ForeignKey(User, on_delete=models.CASCADE)` | Links order to Django's built-in User model. `CASCADE` = if the user is deleted, their orders are deleted too |
| `status` | `CharField(max_length=20, choices=STATUS_CHOICES)` | Limited set of valid values (pending/shipped/delivered) — `choices` prevents typos/invalid data |
| `created_at` | `DateTimeField(auto_now_add=True)` | Automatically set once, when the order is first created — never changes after |

## OrderItem (the "join" between Order and Product)
| Field | Type | Why |
|---|---|---|
| `order` | `ForeignKey(Order, on_delete=models.CASCADE, related_name='items')` | Links this item to its parent order. `related_name='items'` lets us write `order.items.all()` |
| `product` | `ForeignKey(Product, on_delete=models.CASCADE)` | Links this item to the product being ordered |
| `quantity` | `PositiveIntegerField(default=1)` | How many of this product in this order |

## Custom Methods Planned
- `Product.is_in_stock()` → returns True/False based on `stock > 0`
- `Product.stock_status()` → returns "In Stock" / "Low Stock" / "Out of Stock" (used by the dynamic template badge)
- `Order.total_price()` → loops through `order.items.all()` and sums `item.quantity * item.product.price`

## Key Design Decisions (and why)
- **DecimalField for price, not FloatField** — floats can introduce rounding errors in money calculations, which is unacceptable even at small scale.
- **`related_name='items'` on OrderItem.order** — without this, we'd have to write `orderitem_set.all()`, which is less readable. `items` is clearer for our use case.
- **`choices` on Order.status** — restricts values at the field level, so invalid statuses can't even be saved, rather than relying on manual validation everywhere.
