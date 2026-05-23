import { create } from "zustand";

interface User {
  uid: string;
  email: string;
  name: string;
  avatar: string;
  token: string;
}

interface AuthStore {
  user: User | null;
  setUser: (u: User | null) => void;
  logout: () => void;
}

export const useAuthStore = create<AuthStore>((set) => ({
  user: null,
  setUser: (user) => set({ user }),
  logout: () => set({ user: null }),
}));
