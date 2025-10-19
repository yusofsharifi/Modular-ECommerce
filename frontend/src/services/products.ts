import api from "./api";
import { Product } from "../types";

export async function fetchProducts(params: {
  q?: string;
  min_price?: number;
  max_price?: number;
  page?: number;
  per_page?: number;
}): Promise<{ items: Product[]; total_pages: number }> {
  const res = await api.get("/api/v1/products", { params });
  return res.data;
}