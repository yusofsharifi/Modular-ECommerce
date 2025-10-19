import React, { useEffect, useState } from "react";
import api from "../../services/api";
import { useForm } from "react-hook-form";
import { Banner } from "../../types";
import { DragDropContext, Droppable, Draggable } from "react-beautiful-dnd";

export default function BannerManager() {
  const [banners, setBanners] = useState<Banner[]>([]);
  const { register, handleSubmit, reset } = useForm<Banner>();
  const [editing, setEditing] = useState<Banner | null>(null);

  useEffect(() => {
    api.get("/banners").then((res) => setBanners(res.data));
  }, []);

  const onSubmit = async (data: Banner) => {
    if (editing) {
      await api.put(`/banners/${editing.id}`, data);
    } else {
      await api.post("/banners", data);
    }
    setEditing(null);
    api.get("/banners").then((res) => setBanners(res.data));
  };

  const handleImageUpload = async (e: React.ChangeEvent<HTMLInputElement>) => {
    if (!e.target.files?.[0]) return;
    const formData = new FormData();
    formData.append("file", e.target.files[0]);
    const res = await api.post("/banners/upload", formData);
    reset({ ...editing, image_url: res.data.url } as Banner);
  };

  const onDragEnd = async (result: any) => {
    if (!result.destination) return;
    const reordered = Array.from(banners);
    const [removed] = reordered.splice(result.source.index, 1);
    reordered.splice(result.destination.index, 0, removed);
    // Update positions in backend
    await Promise.all(
      reordered.map((b, idx) =>
        api.put(`/banners/${b.id}`, { position: idx + 1 })
      )
    );
    setBanners(reordered);
  };

  return (
    <div className="p-6">
      <h2 className="text-xl mb-4 font-bold">مدیریت بنرها</h2>
      <form onSubmit={handleSubmit(onSubmit)} className="mb-6 space-y-4">
        <input {...register("title", { required: true })} placeholder="عنوان" className="border rounded px-3 py-2 w-full" />
        <input {...register("link")} placeholder="لینک" className="border rounded px-3 py-2 w-full" />
        <input type="number" {...register("position", { valueAsNumber: true })} placeholder="موقعیت" className="border rounded px-3 py-2 w-full" />
        <input type="checkbox" {...register("is_active")} /> فعال
        <input type="date" {...register("start_date")} />
        <input type="date" {...register("end_date")} />
        <input type="file" onChange={handleImageUpload} />
        <button type="submit" className="bg-blue-600 text-white px-4 py-2 rounded">ذخیره</button>
      </form>
      <DragDropContext onDragEnd={onDragEnd}>
        <Droppable droppableId="banner-list">
          {(provided) => (
            <div ref={provided.innerRef} {...provided.droppableProps}>
              {banners.map((b, idx) => (
                <Draggable key={b.id} draggableId={b.id.toString()} index={idx}>
                  {(prov) => (
                    <div
                      ref={prov.innerRef}
                      {...prov.draggableProps}
                      {...prov.dragHandleProps}
                      className="flex items-center gap-4 mb-2 border p-2 rounded"
                    >
                      <img src={b.image_url} alt={b.title} className="h-12 w-24 object-cover rounded" />
                      <div>{b.title}</div>
                      <button className="bg-yellow-500 px-2 py-1 rounded" onClick={() => setEditing(b)}>ویرایش</button>
                    </div>
                  )}
                </Draggable>
              ))}
              {provided.placeholder}
            </div>
          )}
        </Droppable>
      </DragDropContext>
    </div>
  );
}