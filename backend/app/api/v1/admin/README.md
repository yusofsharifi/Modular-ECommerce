# Admin Endpoints Structure

- `/admin/dashboard` : Analytics widgets (sales, users, views)
- `/admin/users?limit=&page=&q=` : Paginated/filterable user list
- `/admin/products?limit=&page=&q=` : Paginated/filterable product list
- `/admin/orders?limit=&page=&status=` : Paginated/filterable order list
- `/admin/tickets?limit=&page=&q=` : Paginated/filterable tickets
- `/admin/banners` : Banner CRUD
- `/admin/reports/analytics` : Dashboard data (sales, new users, most viewed)
- `/admin/reports` : General reports (sales, visitors, etc.)

All endpoints require JWT (`role=admin`).