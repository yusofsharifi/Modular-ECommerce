import React, { useState } from "react";
import { useQuery } from "@tanstack/react-query";
import { fetchProducts } from "../services/products";
import { Product } from "../types";

const PAGE_SIZE = 12;

export default function ListProducts() {
  const [q, setQ] = useState("");
  const [minPrice, setMinPrice] = useState<number | undefined>();
  const [maxPrice, setMaxPrice] = useState<number | undefined>();
  const [page, setPage] = useState(1);

  const { data, isLoading, error } = useQuery({
    queryKey: ["products", { q, minPrice, maxPrice, page }],
    queryFn: () =>
      fetchProducts({
        q,
        min_price: minPrice,
        max_price: maxPrice,
        page,
        per_page: PAGE_SIZE,
      }),
    keepPreviousData: true,
  });

  const totalPages = data?.total_pages || 1;

  return (
    <div className="max-w-6xl mx-auto p-4">
      <div className="flex flex-col md:flex-row gap-4 mb-4">
        <input
          type="text"
          placeholder="جستجو..."
          className="border rounded px-3 py-2 w-full md:w-1/3"
          value={q}
          onChange={(e) => setQ(e.target.value)}
        />
        <input
          type="number"
          min={0}
          placeholder="حداقل قیمت"
          className="border rounded px-3 py-2 w-full md:w-1/6"
          value={minPrice ?? ""}
          onChange={(e) => setMinPrice(Number(e.target.value) || undefined)}
        />
        <input
          type="number"
          min={0}
          placeholder="حداکثر قیمت"
          className="border rounded px-3 py-2 w-full md:w-1/6"
          value={maxPrice ?? ""}
          onChange={(e) => setMaxPrice(Number(e.target.value) || undefined)}
        />
        {/* Autosuggest can be plugged in here */}
      </div>

      {isLoading ? (
        <div className="text-center py-8">در حال بارگذاری...</div>
      ) : error ? (
        <div className="text-red-500 py-4">خطا در دریافت محصولات.</div>
      ) : (
        <>
          <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-6">
            {data?.items.map((product: Product) => (
              <div
                key={product.id}
                className="bg-white shadow rounded p-4 flex flex-col"
              >
                <img
                  src={product.image || "/placeholder.png"}
                  alt={product.title}
                  className="h-40 object-cover mb-2 rounded"
                />
                <h3 className="font-bold mb-1">{product.title}</h3>
                <div className="text-sm text-gray-500">{product.brand}</div>
                <div className="mt-auto font-semibold text-green-600">
                  {product.price.toLocaleString()} تومان
                </div>
              </div>
            ))}
          </div>
          <div className="flex items-center justify-center gap-2 mt-6">
            <button
              className="px-3 py-1 rounded bg-gray-200"
              disabled={page === 1}
              onClick={() => setPage((p) => Math.max(1, p - 1))}
            >
              قبلی
            </button>
            <span>
              صفحه {page} از {totalPages}
            </span>
            <button
              className="px-3 py-1 rounded bg-gray-200"
              disabled={page === totalPages}
              onClick={() => setPage((p) => Math.min(totalPages, p + 1))}
            >
              بعدی
            </button>
          </div>
        </>
      )}
    </div>
  );
}