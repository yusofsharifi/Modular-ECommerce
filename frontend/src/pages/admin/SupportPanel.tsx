import React, { useEffect, useState } from "react";
import api from "../../services/api";
import { Ticket, Message } from "../../types";
import { io } from "socket.io-client";

export default function SupportPanel() {
  const [tickets, setTickets] = useState<Ticket[]>([]);
  const [selected, setSelected] = useState<Ticket | null>(null);
  const [messages, setMessages] = useState<Message[]>([]);
  const [newMsg, setNewMsg] = useState("");
  const socket = io("/");

  useEffect(() => {
    api.get("/tickets/admin").then((res) => setTickets(res.data));
  }, []);

  useEffect(() => {
    if (selected) {
      api.get(`/tickets/${selected.id}/messages`).then((res) => setMessages(res.data));
      socket.emit("join_ticket", { ticket_id: selected.id });
      socket.on("new_message", (msg) => {
        if (msg.ticket_id === selected.id) {
          setMessages((prev) => [...prev, msg.message]);
        }
      });
    }
    // eslint-disable-next-line
  }, [selected]);

  const sendMessage = async () => {
    await api.post(`/tickets/${selected?.id}/messages`, { ticket_id: selected?.id, text: newMsg });
    socket.emit("send_message", { ticket_id: selected?.id, message: { text: newMsg } });
    setNewMsg("");
  };

  return (
    <div className="p-6">
      <h2 className="text-xl mb-4 font-bold">پنل ادمین پشتیبانی</h2>
      <div className="flex gap-6">
        <div>
          <h3>تیکت‌ها</h3>
          <ul>
            {tickets.map((t) => (
              <li key={t.id}>
                <button onClick={() => setSelected(t)} className="text-blue-600 underline">{t.subject}</button>
              </li>
            ))}
          </ul>
        </div>
        <div>
          {selected && (
            <div>
              <h4>{selected.subject}</h4>
              <div className="border rounded h-64 overflow-y-auto p-2 mb-2">
                {messages.map((m, i) => (
                  <div key={i}>{m.text}</div>
                ))}
              </div>
              <input value={newMsg} onChange={e => setNewMsg(e.target.value)} className="border px-2 py-1 rounded" />
              <button onClick={sendMessage} className="bg-green-600 text-white px-4 py-2 ml-2 rounded">ارسال</button>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}