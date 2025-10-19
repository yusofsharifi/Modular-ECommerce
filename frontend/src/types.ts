export interface Ticket {
  id: number;
  user_id: number;
  subject: string;
  status: string;
  priority: string;
  created_at: string;
}

export interface Message {
  id?: number;
  ticket_id: number;
  sender_id?: number;
  text: string;
  timestamp?: string;
  attachments?: string;
}