import React from "react";
import { BrowserRouter, Routes, Route, Navigate } from "react-router-dom";
import AdminLayout from "./pages/admin/AdminLayout";
import Dashboard from "./pages/admin/Dashboard";
import UsersPage from "./pages/admin/UsersPage";
import ProductsPage from "./pages/admin/ProductsPage";
import OrdersPage from "./pages/admin/OrdersPage";
import TicketsPage from "./pages/admin/TicketsPage";
import BannersPage from "./pages/admin/BannersPage";
import ReportsPage from "./pages/admin/ReportsPage";
// ...import other pages

export default function App() {
  // TODO: Add JWT auth and admin role check
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/admin" element={<AdminLayout />}>
          <Route path="dashboard" element={<Dashboard />} />
          <Route path="users" element={<UsersPage />} />
          <Route path="products" element={<ProductsPage />} />
          <Route path="orders" element={<OrdersPage />} />
          <Route path="tickets" element={<TicketsPage />} />
          <Route path="banners" element={<BannersPage />} />
          <Route path="reports" element={<ReportsPage />} />
          <Route index element={<Navigate to="dashboard" />} />
        </Route>
        {/* Other routes */}
      </Routes>
    </BrowserRouter>
  );
}