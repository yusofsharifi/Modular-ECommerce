import React, { useState } from "react";
import { useQuery, useMutation } from "@tanstack/react-query";
import { fetchAdminProducts, createProduct, updateProduct, deleteProduct } from "../../services/adminProducts";
import ProductEditor from "./ProductEditor";
import { Product } from "../../types";

export default function AdminProductsPage() {
  const { data, refetch } = useQuery({
    queryKey: ["admin-products"],
    queryFn: fetchAdminProducts,
  });
  const [editing, setEditing] = useState<Product | undefined>(undefined);

  const createMutation = useMutation({ mutationFn: createProduct, onSuccess: refetch });
  const updateMutation = useMutation({ mutationFn: updateProduct, onSuccess: refetch });
  const deleteMutation = useMutation({ mutationFn: deleteProduct, onSuccess: refetch });

  return (
    <div className="p-6">
      <h2 className="text-xl font-bold mb-4">محصولات</h2>
      <button
        className="bg-green-500 text-white px-4 py-2 rounded mb-4"
        onClick={() => setEditing({} as Product)}
      >
        افزودن محصول جدید
      </button>
      {editing && (
        <ProductEditor
          product={editing}
          onSave={(data) => {
            if (editing && editing.id) {
              updateMutation.mutate({ id: editing.id, ...data });
            } else {
              createMutation.mutate(data);
            }
            setEditing(undefined);
          }}
        />
      )}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4 mt-6">
        {data?.map((product: Product) => (
          <div key={product.id} className="border rounded p-4 shadow">
            <div className="font-bold">{product.title}</div>
            <div className="text-sm">{product.slug}</div>
            <div className="mt-2 flex gap-2">
              <button
                className="bg-blue-500 text-white px-2 py-1 rounded"
                onClick={() => setEditing(product)}
              >
                ویرایش
              </button>
              <button
                className="bg-red-500 text-white px-2 py-1 rounded"
                onClick={() => deleteMutation.mutate(product.id)}
              >
                حذف
              </button>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}