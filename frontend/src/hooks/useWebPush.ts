import { useEffect } from "react";
import { subscribeToPush } from "../services/webpush";

export function useWebPush() {
  useEffect(() => {
    subscribeToPush();
  }, []);
}