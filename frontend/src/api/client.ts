import axios from "axios";

// Falls back to localhost; set VITE_API_BASE in .env to your laptop's LAN IP
// (e.g. http://192.168.1.42:8000) when testing from your phone.
const baseURL = import.meta.env.VITE_API_BASE || "http://localhost:8000";

const api = axios.create({ baseURL });

export interface Player {
  id: number;
  name: string;
  level: number;
  total_xp: number;
  HP: number;
  MP: number;
  STR: number;
  VIT: number;
  AGI: number;
  INT: number;
  CHA: number;
  LUK: number;
  coins: number;
}

export interface Category {
  id: number;
  name: string;
  flavor_name: string;
}

export interface Quest {
  id: number;
  category_id: number;
  name: string;
  description: string;
  attribute: string | null;
  points: number;
  is_variable: boolean;
  is_coins: boolean;
  frequency: string;
}

export const getPlayer = () => api.get<Player>("/player").then((r) => r.data);
export const getCategories = () => api.get<Category[]>("/categories").then((r) => r.data);
export const getQuests = () => api.get<Quest[]>("/quests").then((r) => r.data);

export const logQuest = (questId: number, logDate: string, amount?: number) =>
  api.post("/quest-logs", null, {
    params: { quest_id: questId, log_date: logDate, amount },
  });

export default api;
