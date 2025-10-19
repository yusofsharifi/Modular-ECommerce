import React, { useState } from "react";
import { Link, Outlet } from "react-router-dom";

export default function AdminLayout() {
  const [dark, setDark] = useState(false);

  return (
    <div className={dark ? "dark bg-gray-900 text-white min-h-screen" : "bg-gray-100 min-h-screen"}>
      <aside className="fixed top-0 left-0 h-full w-56 bg-white dark:bg-gray-800 shadow-lg z-10">
        <div className="p-6 font-bold text-xl">Admin Panel</div>
        <nav className="flex flex-col gap-2 px-6">
          <Link to="/admin/dashboard" className="py-2">داشبورد</Link>
          <Link to="/admin/users" className="py-2">کاربران</Link>
          <Link to="/admin/products" className="py-2">محصولات</Link>
          <Link to="/admin/orders" className="py-2">سفارشات</Link>
          <Link to="/admin/tickets" className="py-2">تیکت‌ها</Link>
          <Link to="/admin/banners" className="py-2">بنرها</Link>
          <Link to="/admin/reports" className="py-2">گزارشات</Link>
        </nav>
      </aside>
      <header className="ml-56 h-16 flex items-center justify-between px-8 bg-white dark:bg-gray-900 shadow">
        <div>پنل مدیریت فروشگاه</div>
        <div className="flex gap-4 items-center">
          <button onClick={() => setDark(d => !d)} className="px-3 py-1 rounded bg-gray-200 dark:bg-gray-700">
            {dark ? "روشن" : "تاریک"}
          </button>
          <div className="relative group">
            <span className="font-bold cursor-pointer">ادمین</span>
            <div className="absolute right-0 top-8 bg-white dark:bg-gray-800 border rounded shadow-lg hidden group-hover:block">
              <button className="block px-4 py-2 w-full text-left">خروج</button>
            </div>
          </div>
        </div>
      </header>
      <main className="ml-56 pt-8 px-8 pb-16">
        <Outlet />
      </main>
    </div>
  );
}