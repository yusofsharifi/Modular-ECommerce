import React from "react";
import api from "../services/api";
import { useNavigate } from "react-router-dom";

export default function PayOrder({ orderId }: { orderId: number }) {
  const navigate = useNavigate();

  const handlePay = async (gateway: "zarinpal" | "meli") => {
    const res = await api.post("/payments/gateway/create", {
      order_id: orderId,
      gateway,
    });
    window.location.href = res.data.payment_url;
  };

  React.useEffect(() => {
    // After redirect, handle callback
    const params = new URLSearchParams(window.location.search);
    const status = params.get("Status");
    const authority = params.get("Authority");
    if (status && authority) {
      api.post(`/payments/gateway/webhook/zarinpal`, {
        payment_id: orderId,
        Status: status,
        Authority: authority,
      }).then(() => {
        navigate("/orders");
      });
    }
  }, [orderId, navigate]);

  return (
    <div>
      <h2>پرداخت سفارش</h2>
      <button
        className="bg-green-600 text-white px-4 py-2 rounded"
        onClick={() => handlePay("zarinpal")}
      >
        پرداخت با زرین‌پال
      </button>
      <button
        className="bg-blue-600 text-white px-4 py-2 rounded ml-2"
        onClick={() => handlePay("meli")}
      >
        پرداخت با بانک ملت
      </button>
    </div>
  );
}