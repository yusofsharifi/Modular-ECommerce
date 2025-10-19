import api from "./api";
import { Product } from "../types";

export async function fetchAdminProducts(): Promise<Product[]> {
  const res = await api.get("/api/v1/admin/products");
  return res.data;
}

export async function createProduct(data: Partial<Product>) {
  return api.post("/api/v1/admin/products", data);
}

export async function updateProduct(data: Partial<Product> & { id: number }) {
  return api.put(`/api/v1/admin/products/${data.id}`, data);
}

export async function deleteProduct(id: number) {
  return api.delete(`/api/v1/admin/products/${id}`);
}