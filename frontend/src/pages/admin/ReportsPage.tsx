import React from "react";
import { useQuery } from "@tanstack/react-query";
import api from "../../services/api";

export default function ReportsPage() {
  const { data, isLoading } = useQuery({
    queryKey: ["admin-reports"],
    queryFn: async () => {
      const res = await api.get("/admin/reports?limit=20&page=1");
      return res.data;
    }
  });

  return (
    <div>
      <h2 className="font-bold text-xl mb-4">گزارشات</h2>
      {isLoading ? (
        <div>در حال بارگذاری...</div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          <div className="bg-white dark:bg-gray-800 rounded shadow p-6">
            <h3 className="font-bold mb-2">گزارش فروش</h3>
            {/* chart or table */}
            <div>فروش: {data?.sales_total ?? "..."}</div>
          </div>
          <div className="bg-white dark:bg-gray-800 rounded shadow p-6">
            <h3 className="font-bold mb-2">گزارش بازدید</h3>
            <div>بازدیدها: {data?.visitors ?? "..."}</div>
          </div>
        </div>
      )}
    </div>
  );
}