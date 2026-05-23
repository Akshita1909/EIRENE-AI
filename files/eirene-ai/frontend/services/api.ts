import axios from "axios";
import { auth } from "@/lib/firebase";

const API = axios.create({ baseURL: process.env.NEXT_PUBLIC_API_URL });

// Inject Firebase ID token on every request
API.interceptors.request.use(async (config) => {
  const token = await auth.currentUser?.getIdToken();
  if (token) config.headers.Authorization = `Bearer ${token}`;
  return config;
});

export const analyzeEmotion  = (text: string) =>
  API.post("/api/analyze-emotion", { text }).then((r) => r.data);

export const saveJournal = (content: string) =>
  API.post("/api/journal", { content }).then((r) => r.data);

export const getJournals = () =>
  API.get("/api/journal").then((r) => r.data);

export const getDashboard = () =>
  API.get("/api/dashboard").then((r) => r.data);

export const checkCrisis = (text: string) =>
  API.post("/api/crisis-check", { text }).then((r) => r.data);

export default API;
