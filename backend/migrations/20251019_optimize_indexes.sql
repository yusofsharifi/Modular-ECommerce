-- Optimize indexes for performance
CREATE INDEX IF NOT EXISTS idx_products_base_price ON products (base_price);
CREATE INDEX IF NOT EXISTS idx_orders_status ON orders (status);
CREATE INDEX IF NOT EXISTS idx_categories_parent_id ON categories (parent_id);
-- Vacuum strategy (can be scheduled via cron)
VACUUM ANALYZE products;
VACUUM ANALYZE orders;
VACUUM ANALYZE categories;