# Rules — Coding Conventions

## Naming
- Models: singular, PascalCase (`Product`, not `Products`)
- Fields: lowercase, snake_case (`created_at`, not `CreatedAt`)
- URL names: lowercase, hyphenated (`product-list`, not `ProductList`)
- Templates: match the view's purpose (`product_list.html` for `ProductListView`)

## Models
- Every model gets at least one custom method if it has business logic (don't put logic in views if it belongs to the model)
- Use `related_name` on ForeignKeys whenever the reverse relationship will be used in code/templates
- Money fields are always `DecimalField`, never `FloatField`

## Views
- Prefer Class-Based Views (`ListView`, `DetailView`) for standard CRUD — only use function-based views when CBVs don't fit naturally
- Keep views thin — business logic (like calculating totals) belongs in the model, not the view

## Templates
- Every page extends `base.html` — no standalone HTML files
- Reusable pieces (badges, pagination) go in `templatetags/`, not copy-pasted across templates

## Admin
- Every model gets registered with a customized `ModelAdmin` (not just plain `admin.site.register()`), even if minimal
- Use `list_filter` and `search_fields` on any model likely to have many rows

## Git (if using version control)
- One commit per completed step/phase (see `phases.md`)
- Commit messages describe *what* changed, e.g. `"Add Product model with stock status method"`
