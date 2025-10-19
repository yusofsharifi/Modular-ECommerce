import React, { useState } from "react";
import { useQuery } from "@tanstack/react-query";
import api from "../../services/api";

export default function ProductsPage() {
  const [q, setQ] = useState("");
  const [page, setPage] = useState(1);

  const { data, isLoading } = useQuery({
    queryKey: ["admin-products", { q, page }],
    queryFn: async () => {
      const res = await api.get("/admin/products", { params: { q, page, limit: 20 } });
      return res.data;
    }
  });

  return (
    <div>
      <h2 className="font-bold text-xl mb-4">محصولات</h2>
      <div className="mb-4 flex gap-2">
        <input value={q} onChange={e => setQ(e.target.value)} className="border px-3 py-2 rounded" placeholder="جستجو..." />
        <button onClick={() => setPage(1)} className="px-3 py-2 rounded bg-blue-600 text-white">جستجو</button>
      </div>
      {isLoading ? (
        <div>در حال بارگذاری...</div>
      ) : (
        <table className="w-full bg-white dark:bg-gray-800 rounded shadow">
          <thead>
            <tr>
              <th className="p-2">عنوان</th>
              <th className="p-2">قیمت پایه</th>
              <th className="p-2">برند</th>
              <th className="p-2">وضعیت</th>
            </tr>
          </thead>
          <tbody>
            {data?.items.map((p: any) => (
              <tr key={p.id}>
                <td className="p-2">{p.title}</td>
                <td className="p-2">{p.base_price}</td>
                <td className="p-2">{p.brand_id}</td>
                <td className="p-2">{p.is_active ? "فعال" : "غیرفعال"}</td>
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