import React, { useEffect, useState } from "react";
import api from "../services/api";
import { Banner } from "../types";

export default function BannerSlider() {
  const [banners, setBanners] = useState<Banner[]>([]);

  useEffect(() => {
    api.get("/banners/active").then((res) => setBanners(res.data));
  }, []);

  return (
    <div className="w-full overflow-x-auto flex gap-4 py-4">
      {banners.map((b) => (
        <a key={b.id} href={b.link || "#"} className="block">
          <img src={b.image_url} alt={b.title} className="h-40 rounded shadow" />
        </a>
      ))}
    </div>
  );
}