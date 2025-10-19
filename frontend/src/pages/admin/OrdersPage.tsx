import React, { useState } from "react";
import { useQuery } from "@tanstack/react-query";
import api from "../../services/api";

export default function OrdersPage() {
  const [status, setStatus] = useState("");
  const [page, setPage] = useState(1);

  const { data, isLoading } = useQuery({
    queryKey: ["admin-orders", { status, page }],
    queryFn: async () => {
      const res = await api.get("/admin/orders", { params: { status, page, limit: 20 } });
      return res.data;
    }
  });

  return (
    <div>
      <h2 className="font-bold text-xl mb-4">سفارشات</h2>
      <div className="mb-4 flex gap-2">
        <select value={status} onChange={e => setStatus(e.target.value)} className="border px-3 py-2 rounded">
          <option value="">همه وضعیت‌ها</option>
          <option value="pending">در انتظار</option>
          <option value="paid">پرداخت‌شده</option>
          <option value="shipped">ارسال‌شده</option>
          <option value="closed">بسته‌شده</option>
        </select>
      </div>
      {isLoading ? (
        <div>در حال بارگذاری...</div>
      ) : (
        <table className="w-full bg-white dark:bg-gray-800 rounded shadow">
          <thead>
            <tr>
              <th className="p-2">کاربر</th>
              <th className="p-2">مبلغ کل</th>
              <th className="p-2">هزینه ارسال</th>
              <th className="p-2">وضعیت</th>
              <th className="p-2">تاریخ</th>
            </tr>
          </thead>
          <tbody>
            {data?.items.map((o: any) => (
              <tr key={o.id}>
                <td className="p-2">{o.user_id}</td>
                <td className="p-2">{o.total_amount}</td>
                <td className="p-2">{o.shipping_cost}</td>
                <td className="p-2">{o.status}</td>
                <td className="p-2">{o.created_at}</td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
      <div className="mt-4 flex justify-center gap-2">
        <button disabled={page <= 1} onClick={() => setPage(page - 1)} className="px-3 py-1 bg-gray-200 rounded">قبلی</button>
        <span>صفحه {page}</span>
        <button onClick={() => setPage(page + 1)} className="px-3 py-1 bg-gray-200 rounded">بعدی</button>
      </div>
    </div>
  );
}