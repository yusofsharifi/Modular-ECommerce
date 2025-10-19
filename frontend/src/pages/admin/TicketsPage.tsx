import React from "react";
import { useQuery } from "@tanstack/react-query";
import api from "../../services/api";

export default function TicketsPage() {
  const { data, isLoading } = useQuery({
    queryKey: ["admin-tickets"],
    queryFn: async () => {
      const res = await api.get("/tickets/admin?limit=20&page=1");
      return res.data;
    }
  });

  return (
    <div>
      <h2 className="font-bold text-xl mb-4">تیکت‌ها</h2>
      {isLoading ? (
        <div>در حال بارگذاری...</div>
      ) : (
        <table className="w-full bg-white dark:bg-gray-800 rounded shadow">
          <thead>
            <tr>
              <th className="p-2">موضوع</th>
              <th className="p-2">کاربر</th>
              <th className="p-2">اولویت</th>
              <th className="p-2">وضعیت</th>
              <th className="p-2">تاریخ</th>
            </tr>
          </thead>
          <tbody>
            {data?.items.map((t: any) => (
              <tr key={t.id}>
                <td className="p-2">{t.subject}</td>
                <td className="p-2">{t.user_id}</td>
                <td className="p-2">{t.priority}</td>
                <td className="p-2">{t.status}</td>
                <td className="p-2">{t.created_at}</td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </div>
  );
}