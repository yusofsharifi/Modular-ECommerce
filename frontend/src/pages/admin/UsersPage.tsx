import React from "react";
import { useQuery } from "@tanstack/react-query";
import api from "../../services/api";

export default function UsersPage() {
  const { data, isLoading } = useQuery({
    queryKey: ["admin-users"],
    queryFn: async () => {
      const res = await api.get("/admin/users?limit=20&page=1");
      return res.data;
    }
  });

  return (
    <div>
      <h2 className="font-bold text-xl mb-4">کاربران</h2>
      {isLoading ? (
        <div>در حال بارگذاری...</div>
      ) : (
        <table className="w-full bg-white dark:bg-gray-800 rounded shadow">
          <thead>
            <tr>
              <th className="p-2">نام</th>
              <th className="p-2">ایمیل</th>
              <th className="p-2">نقش</th>
              <th className="p-2">وضعیت</th>
            </tr>
          </thead>
          <tbody>
            {data?.items.map((u: any) => (
              <tr key={u.id}>
                <td className="p-2">{u.name}</td>
                <td className="p-2">{u.email}</td>
                <td className="p-2">{u.role}</td>
                <td className="p-2">{u.is_active ? "فعال" : "غیرفعال"}</td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </div>
  );
}