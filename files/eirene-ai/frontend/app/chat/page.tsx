"use client";
import { useState, useRef, useEffect } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { auth } from "@/lib/firebase";
import { useAuthStore } from "@/store/authStore";

interface Message {
  id: string; role: "user" | "assistant";
  content: string; emotion?: string; streaming?: boolean;
}

const EMOTION_COLORS: Record<string, string> = {
  happy: "#22c55e", sad: "#60a5fa", anxious: "#f59e0b",
  angry: "#ef4444", lonely: "#a78bfa", burnout: "#f97316", neutral: "#94a3b8",
};

const CRISIS_RESOURCES = [
  { name: "iCall India", number: "9152987821" },
  { name: "Vandrevala Foundation", number: "1860-2662-345" },
  { name: "NIMHANS", number: "080-46110007" },
];

export default function ChatPage() {
  const [messages, setMessages]   = useState<Message[]>([]);
  const [input, setInput]         = useState("");
  const [loading, setLoading]     = useState(false);
  const [crisis, setCrisis]       = useState(false);
  const bottomRef = useRef<HTMLDivElement>(null);
  const user = useAuthStore((s) => s.user);

  useEffect(() => { bottomRef.current?.scrollIntoView({ behavior: "smooth" }); }, [messages]);

  // Initial greeting
  useEffect(() => {
    setMessages([{
      id: "init", role: "assistant", emotion: "happy",
      content: `Hi${user?.name ? `, ${user.name}` : ""}! 🌸 I'm Eirene. I'm here to listen, support, and walk alongside you. How are you feeling today?`
    }]);
  }, []);

  const sendMessage = async () => {
    if (!input.trim() || loading) return;
    const userMsg: Message = { id: Date.now().toString(), role: "user", content: input };
    setMessages((prev) => [...prev, userMsg]);
    const query = input;
    setInput(""); setLoading(true);

    try {
      const token = await auth.currentUser?.getIdToken();
      const res = await fetch(`${process.env.NEXT_PUBLIC_API_URL}/api/chat`, {
        method: "POST",
        headers: { "Content-Type": "application/json", Authorization: `Bearer ${token}` },
        body: JSON.stringify({ message: query }),
      });

      const data = await res.json();

      // Crisis detected — non-streaming response
      if (data.crisis) { setCrisis(true); setLoading(false); return; }

      // Streaming response
      const replyId = Date.now().toString() + "-ai";
      setMessages((prev) => [...prev, { id: replyId, role: "assistant", content: "", streaming: true, emotion: data.emotion }]);

      const reader = res.body?.getReader();
      const decoder = new TextDecoder();
      let full = "";

      while (true) {
        const { done, value } = await (reader?.read() ?? { done: true, value: undefined });
        if (done) break;
        const chunk = decoder.decode(value);
        const lines  = chunk.split("\n").filter((l) => l.startsWith("data: "));
        for (const line of lines) {
          try {
            const parsed = JSON.parse(line.slice(6));
            if (parsed.token) {
              full += parsed.token;
              setMessages((prev) => prev.map((m) => m.id === replyId ? { ...m, content: full } : m));
            }
            if (parsed.done) {
              setMessages((prev) => prev.map((m) => m.id === replyId ? { ...m, streaming: false } : m));
            }
          } catch { /* ignore parse errors */ }
        }
      }
    } catch {
      setMessages((prev) => [...prev, { id: "err", role: "assistant", content: "I'm having a moment — please try again." }]);
    } finally { setLoading(false); }
  };

  return (
    <div className="flex h-screen bg-[#0A0A0F]">
      {/* Sidebar */}
      <aside className="hidden md:flex w-64 glass border-r border-white/5 flex-col p-4 gap-3">
        <div className="text-lg font-bold glow-text mb-4">Eirene AI</div>
        {["/chat", "/journal", "/dashboard", "/settings"].map((path) => (
          <a key={path} href={path}
            className="glass-hover px-4 py-2 rounded-xl text-sm capitalize text-white/70 hover:text-white">
            {path.slice(1)}
          </a>
        ))}
      </aside>

      {/* Main chat */}
      <div className="flex-1 flex flex-col">
        {/* Header */}
        <header className="glass border-b border-white/5 px-6 py-4 flex items-center gap-4">
          <motion.div animate={{ scale: [1, 1.1, 1] }} transition={{ duration: 3, repeat: Infinity }}
            className="w-10 h-10 rounded-full bg-gradient-to-br from-purple-600 to-pink-600 flex items-center justify-center text-lg shadow-glow-sm">
            🌸
          </motion.div>
          <div>
            <div className="font-semibold">Eirene</div>
            <div className="text-xs text-white/40">Your emotional wellness companion</div>
          </div>
        </header>

        {/* Messages */}
        <div className="flex-1 overflow-y-auto p-6 space-y-4">
          <AnimatePresence>
            {messages.map((msg) => (
              <motion.div key={msg.id}
                initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }}
                className={`flex ${msg.role === "user" ? "justify-end" : "justify-start"} gap-3`}>
                {msg.role === "assistant" && (
                  <div className="w-8 h-8 rounded-full bg-gradient-to-br from-purple-600 to-pink-600 flex items-center justify-center text-sm flex-shrink-0 mt-1">
                    🌸
                  </div>
                )}
                <div className={`max-w-[70%] ${msg.role === "user"
                  ? "bg-purple-600/30 border border-purple-500/30"
                  : "glass"} rounded-2xl px-4 py-3`}>
                  <p className="text-sm leading-relaxed whitespace-pre-wrap">{msg.content}
                    {msg.streaming && <span className="inline-block w-1 h-4 bg-purple-400 ml-1 animate-pulse" />}
                  </p>
                  {msg.emotion && msg.emotion !== "neutral" && (
                    <div className="mt-2 flex items-center gap-1">
                      <div className="w-2 h-2 rounded-full" style={{ background: EMOTION_COLORS[msg.emotion] }} />
                      <span className="text-xs" style={{ color: EMOTION_COLORS[msg.emotion] }}>{msg.emotion}</span>
                    </div>
                  )}
                </div>
              </motion.div>
            ))}
          </AnimatePresence>
          {loading && (
            <div className="flex gap-3">
              <div className="w-8 h-8 rounded-full bg-gradient-to-br from-purple-600 to-pink-600 flex items-center justify-center text-sm">🌸</div>
              <div className="glass rounded-2xl px-4 py-3 flex gap-1 items-center">
                {[0,1,2].map((i) => (
                  <motion.div key={i} animate={{ y: [0,-4,0] }} transition={{ delay: i*0.15, repeat: Infinity, duration: 0.8 }}
                    className="w-2 h-2 bg-purple-400 rounded-full" />
                ))}
              </div>
            </div>
          )}
          <div ref={bottomRef} />
        </div>

        {/* Input */}
        <div className="glass border-t border-white/5 p-4">
          <div className="flex gap-3 max-w-4xl mx-auto">
            <input value={input} onChange={(e) => setInput(e.target.value)}
              onKeyDown={(e) => e.key === "Enter" && !e.shiftKey && sendMessage()}
              placeholder="Share how you're feeling..."
              className="flex-1 bg-white/5 border border-white/10 rounded-xl px-4 py-3 text-sm focus:outline-none focus:border-purple-500/50 transition-colors" />
            <button onClick={sendMessage} disabled={loading || !input.trim()} className="btn-primary px-5">
              →
            </button>
          </div>
        </div>
      </div>

      {/* Crisis Modal */}
      <AnimatePresence>
        {crisis && (
          <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} exit={{ opacity: 0 }}
            className="fixed inset-0 bg-black/80 flex items-center justify-center z-50 p-4">
            <motion.div initial={{ scale: 0.9 }} animate={{ scale: 1 }}
              className="glass max-w-md w-full p-8 border border-red-500/30 rounded-2xl text-center">
              <div className="text-4xl mb-4">💙</div>
              <h2 className="text-xl font-bold mb-3">We're here for you</h2>
              <p className="text-white/60 text-sm mb-6">
                We noticed your message and want to make sure you're safe.
                Please reach out to one of these trained professionals right now.
              </p>
              <div className="space-y-3 mb-6">
                {CRISIS_RESOURCES.map((r) => (
                  <div key={r.name} className="glass p-3 rounded-xl flex justify-between items-center">
                    <span className="text-sm font-medium">{r.name}</span>
                    <span className="text-purple-400 font-mono text-sm">{r.number}</span>
                  </div>
                ))}
              </div>
              <button onClick={() => setCrisis(false)} className="btn-ghost w-full text-sm">
                I'm safe, continue
              </button>
            </motion.div>
          </motion.div>
        )}
      </AnimatePresence>
    </div>
  );
}
