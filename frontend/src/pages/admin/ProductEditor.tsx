import React from "react";
import { useForm } from "react-hook-form";
import { Product } from "../../types";

type ProductFormInputs = {
  title: string;
  slug: string;
  description: string;
  base_price: number;
  brand_id: number;
  attributes?: Record<string, any>;
};

export default function ProductEditor({
  product,
  onSave,
}: {
  product?: Product;
  onSave: (data: ProductFormInputs) => void;
}) {
  const { register, handleSubmit, reset } = useForm<ProductFormInputs>({
    defaultValues: product || {},
  });

  React.useEffect(() => {
    reset(product || {});
  }, [product]);

  return (
    <form
      onSubmit={handleSubmit(onSave)}
      className="max-w-lg mx-auto bg-white shadow rounded p-6 space-y-4"
    >
      <input
        {...register("title", { required: true })}
        className="border rounded px-3 py-2 w-full"
        placeholder="عنوان محصول"
      />
      <input
        {...register("slug", { required: true })}
        className="border rounded px-3 py-2 w-full"
        placeholder="Slug (url)"
      />
      <textarea
        {...register("description")}
        className="border rounded px-3 py-2 w-full"
        placeholder="توضیحات"
      />
      <input
        {...register("base_price", { valueAsNumber: true })}
        type="number"
        className="border rounded px-3 py-2 w-full"
        placeholder="قیمت پایه"
      />
      <input
        {...register("brand_id", { valueAsNumber: true })}
        type="number"
        className="border rounded px-3 py-2 w-full"
        placeholder="شناسه برند"
      />
      {/* For attributes, could use JSON textarea or dynamic fields */}
      <button
        type="submit"
        className="bg-blue-600 text-white rounded px-4 py-2 font-semibold"
      >
        ذخیره محصول
      </button>
    </form>
  );
}