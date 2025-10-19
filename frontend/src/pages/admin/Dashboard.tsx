import React from "react";
import { useQuery } from "@tanstack/react-query";
import api from "../../services/api";

export default function Dashboard() {
  const { data: stats } = useQuery({
    queryKey: ["admin-dashboard"],
    queryFn: async () => {
      const res = await api.get("/admin/reports/analytics");
      return res.data;
    }
  });

  return (
    <div>
      <h2 className="font-bold text-2xl mb-6">داشبورد مدیریت</h2>
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div className="p-6 bg-white dark:bg-gray-800 rounded shadow flex flex-col items-center">
          <span className="text-4xl font-bold">{stats?.total_sales ?? "..."}</span>
          <span className="mt-2 text-gray-500">مجموع فروش</span>
        </div>
        <div className="p-6 bg-white dark:bg-gray-800 rounded shadow flex flex-col items-center">
          <span className="text-4xl font-bold">{stats?.new_users ?? "..."}</span>
          <span className="mt-2 text-gray-500">کاربران جدید</span>
        </div>
        <div className="p-6 bg-white dark:bg-gray-800 rounded shadow flex flex-col items-center">
          <span className="text-4xl font-bold">{stats?.most_viewed_product?.title ?? "..."}</span>
          <span className="mt-2 text-gray-500">محبوب‌ترین محصول</span>
        </div>
      </div>
    </div>
  );
}