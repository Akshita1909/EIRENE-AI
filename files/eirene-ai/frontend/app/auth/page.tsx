"use client";
import { useState } from "react";
import { motion } from "framer-motion";
import { signInWithPopup, signInWithEmailAndPassword, createUserWithEmailAndPassword } from "firebase/auth";
import { auth, googleProvider } from "@/lib/firebase";
import { useAuthStore } from "@/store/authStore";
import { useRouter } from "next/navigation";

export default function AuthPage() {
  const [isLogin, setIsLogin] = useState(true);
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);
  const setUser = useAuthStore((s) => s.setUser);
  const router = useRouter();

  const handleFirebaseUser = async (fbUser: any) => {
    const token = await fbUser.getIdToken();
    setUser({ uid: fbUser.uid, email: fbUser.email, name: fbUser.displayName || "Friend", avatar: fbUser.photoURL || "", token });
    router.push("/chat");
  };

  const handleGoogle = async () => {
    setLoading(true); setError("");
    try { const r = await signInWithPopup(auth, googleProvider); await handleFirebaseUser(r.user); }
    catch (e: any) { setError(e.message); }
    finally { setLoading(false); }
  };

  const handleEmail = async (e: React.FormEvent) => {
    e.preventDefault(); setLoading(true); setError("");
    try {
      const fn = isLogin ? signInWithEmailAndPassword : createUserWithEmailAndPassword;
      const r = await fn(auth, email, password);
      await handleFirebaseUser(r.user);
    } catch (e: any) { setError(e.message); }
    finally { setLoading(false); }
  };

  return (
    <div className="min-h-screen bg-[#0A0A0F] flex items-center justify-center px-4">
      <motion.div initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }}
        className="glass p-8 w-full max-w-md">
        <div className="text-center mb-8">
          <div className="text-4xl mb-3">🌸</div>
          <h1 className="text-2xl font-bold glow-text">Eirene AI</h1>
          <p className="text-white/50 text-sm mt-1">{isLogin ? "Welcome back" : "Begin your wellness journey"}</p>
        </div>

        {error && <div className="bg-red-500/10 border border-red-500/30 rounded-xl p-3 mb-4 text-sm text-red-400">{error}</div>}

        <button onClick={handleGoogle} disabled={loading}
          className="w-full glass-hover p-3 rounded-xl flex items-center justify-center gap-3 mb-6 text-sm font-medium">
          <span>🔍</span> Continue with Google
        </button>

        <div className="flex items-center gap-3 mb-6">
          <div className="flex-1 h-px bg-white/10" />
          <span className="text-white/30 text-xs">or</span>
          <div className="flex-1 h-px bg-white/10" />
        </div>

        <form onSubmit={handleEmail} className="space-y-4">
          <input type="email" value={email} onChange={(e) => setEmail(e.target.value)}
            placeholder="Email address" required
            className="w-full bg-white/5 border border-white/10 rounded-xl px-4 py-3 text-sm focus:outline-none focus:border-purple-500/50 transition-colors" />
          <input type="password" value={password} onChange={(e) => setPassword(e.target.value)}
            placeholder="Password" required
            className="w-full bg-white/5 border border-white/10 rounded-xl px-4 py-3 text-sm focus:outline-none focus:border-purple-500/50 transition-colors" />
          <button type="submit" disabled={loading} className="btn-primary w-full">
            {loading ? "Please wait..." : isLogin ? "Sign In" : "Create Account"}
          </button>
        </form>

        <p className="text-center text-sm text-white/40 mt-6">
          {isLogin ? "New here? " : "Already have an account? "}
          <button onClick={() => setIsLogin(!isLogin)} className="text-purple-400 hover:text-purple-300">
            {isLogin ? "Create account" : "Sign in"}
          </button>
        </p>
      </motion.div>
    </div>
  );
}
