import React from "react";
import { useQuery } from "@tanstack/react-query";
import api from "../../../services/api";
import { Bar, Pie } from "react-chartjs-2";

export default function AnalyticsSummary() {
  const { data: summary } = useQuery({
    queryKey: ["analytics-summary"],
    queryFn: async () => (await api.get("/analytics/summary")).data,
  });
  const { data: topProducts } = useQuery({
    queryKey: ["analytics-top-products"],
    queryFn: async () => (await api.get("/analytics/top-products")).data,
  });
  const { data: traffic } = useQuery({
    queryKey: ["analytics-traffic"],
    queryFn: async () => (await api.get("/analytics/traffic")).data,
  });

  return (
    <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
      <div className="bg-white rounded shadow p-6">
        <h3 className="font-bold mb-2">بازدید و نشست‌ها</h3>
        <div>بازدید صفحات: {summary?.total_views ?? "..."}</div>
        <div>تعداد نشست‌ها: {summary?.total_sessions ?? "..."}</div>
        <div>میانگین مدت نشست: {summary?.avg_duration?.toFixed(1) ?? "..."} ثانیه</div>
      </div>
      <div className="bg-white rounded shadow p-6">
        <h3 className="font-bold mb-2">محصولات پربازدید</h3>
        <Bar
          data={{
            labels: topProducts?.map((p: any) => p.product_id),
            datasets: [{
              label: "بازدید",
              data: topProducts?.map((p: any) => p.views),
              backgroundColor: "rgba(59,130,246,0.7)",
            }]
          }}
        />
      </div>
      <div className="bg-white rounded shadow p-6">
        <h3 className="font-bold mb-2">منابع ترافیک</h3>
        <Pie
          data={{
            labels: traffic?.referrers.map((r: any) => r.referrer),
            datasets: [{
              data: traffic?.referrers.map((r: any) => r.count),
              backgroundColor: ["#3b82f6", "#10b981", "#f59e42", "#ef4444"],
            }]
          }}
        />
        <h4 className="font-bold mt-4">دستگاه‌ها</h4>
        <ul>
          {traffic?.devices.map((d: any) => (
            <li key={d.device}>{d.device}: {d.count}</li>
          ))}
        </ul>
      </div>
    </div>
  );
}