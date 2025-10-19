import React, { useEffect, useState } from "react";
import { useWebPush } from "../hooks/useWebPush";

export default function Notifications() {
  useWebPush();
  const [messages, setMessages] = useState<string[]>([]);

  useEffect(() => {
    if ("serviceWorker" in navigator) {
      navigator.serviceWorker.addEventListener("message", (event) => {
        setMessages((prev) => [...prev, event.data]);
      });
    }
  }, []);

  return (
    <div>
      <h2>Notifications</h2>
      <ul>
        {messages.map((msg, i) => (
          <li key={i}>{msg}</li>
        ))}
      </ul>
    </div>
  );
}