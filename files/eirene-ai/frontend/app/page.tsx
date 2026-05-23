"use client";
import { motion } from "framer-motion";
import Link from "next/link";

const features = [
  { icon: "💬", title: "Empathetic AI Chat",       desc: "Real-time conversations with long-term memory that truly understands you." },
  { icon: "📔", title: "AI Journal Analysis",      desc: "Write your thoughts and get wellness scores, insights, and affirmations." },
  { icon: "📊", title: "Emotional Analytics",      desc: "Beautiful dashboards tracking your mood trends and emotional patterns." },
  { icon: "🛡️", title: "Crisis Detection",         desc: "Intelligent safety layer that connects you to real support when it matters most." },
  { icon: "🧠", title: "Vector Memory",            desc: "Eirene remembers your journey — every session builds on the last." },
  { icon: "🌙", title: "Always Available",         desc: "24/7 compassionate presence, no judgment, no wait times." },
];

export default function LandingPage() {
  return (
    <main className="min-h-screen bg-[#0A0A0F] overflow-hidden">
      {/* Animated background orbs */}
      <div className="fixed inset-0 pointer-events-none">
        <motion.div
          animate={{ scale: [1, 1.2, 1], opacity: [0.3, 0.5, 0.3] }}
          transition={{ duration: 8, repeat: Infinity }}
          className="absolute top-1/4 left-1/4 w-96 h-96 bg-purple-700/20 rounded-full blur-3xl"
        />
        <motion.div
          animate={{ scale: [1.2, 1, 1.2], opacity: [0.2, 0.4, 0.2] }}
          transition={{ duration: 10, repeat: Infinity }}
          className="absolute bottom-1/4 right-1/4 w-80 h-80 bg-pink-700/20 rounded-full blur-3xl"
        />
      </div>

      {/* Nav */}
      <nav className="relative z-10 flex items-center justify-between px-8 py-6 max-w-7xl mx-auto">
        <span className="text-2xl font-bold glow-text">Eirene AI</span>
        <div className="flex gap-4">
          <Link href="/auth" className="btn-ghost text-sm">Sign In</Link>
          <Link href="/auth" className="btn-primary text-sm">Get Started Free</Link>
        </div>
      </nav>

      {/* Hero */}
      <section className="relative z-10 max-w-5xl mx-auto text-center px-6 pt-20 pb-32">
        <motion.div
          initial={{ opacity: 0, y: 30 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8 }}
        >
          {/* Floating orb */}
          <motion.div
            animate={{ y: [0, -15, 0] }}
            transition={{ duration: 4, repeat: Infinity, ease: "easeInOut" }}
            className="mx-auto mb-10 w-28 h-28 rounded-full bg-gradient-to-br from-purple-600 to-pink-600 shadow-glow flex items-center justify-center text-5xl"
          >
            🌸
          </motion.div>

          <h1 className="text-6xl md:text-7xl font-bold mb-6 leading-tight">
            Your AI Companion<br />
            <span className="glow-text">for Mental Wellness</span>
          </h1>
          <p className="text-xl text-white/60 max-w-2xl mx-auto mb-10">
            Eirene listens, remembers, and adapts — providing empathetic support,
            emotional insights, and a safe space to grow.
          </p>
          <div className="flex gap-4 justify-center flex-wrap">
            <Link href="/auth" className="btn-primary text-lg px-8 py-4">
              Start Your Journey →
            </Link>
            <a href="#features" className="btn-ghost text-lg px-8 py-4">
              See How It Works
            </a>
          </div>
        </motion.div>
      </section>

      {/* Features */}
      <section id="features" className="relative z-10 max-w-7xl mx-auto px-6 pb-24">
        <h2 className="text-4xl font-bold text-center mb-4">Everything you need to thrive</h2>
        <p className="text-white/50 text-center mb-16">Intelligent tools built with your wellbeing at the center.</p>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {features.map((f, i) => (
            <motion.div
              key={f.title}
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              transition={{ delay: i * 0.1 }}
              className="glass p-6 hover:border-purple-500/30 transition-all duration-300"
            >
              <div className="text-3xl mb-4">{f.icon}</div>
              <h3 className="text-lg font-semibold mb-2">{f.title}</h3>
              <p className="text-white/50 text-sm leading-relaxed">{f.desc}</p>
            </motion.div>
          ))}
        </div>
      </section>

      {/* CTA */}
      <section className="relative z-10 max-w-3xl mx-auto text-center px-6 pb-24">
        <div className="glass p-12">
          <h2 className="text-4xl font-bold mb-4">Ready to feel understood?</h2>
          <p className="text-white/50 mb-8">Join thousands finding clarity and calm with Eirene AI.</p>
          <Link href="/auth" className="btn-primary text-lg px-10 py-4">
            Start for Free — No Credit Card
          </Link>
        </div>
      </section>

      <footer className="relative z-10 text-center py-8 text-white/30 text-sm">
        © 2026 Eirene AI · Built with care by Akshita Jangi
      </footer>
    </main>
  );
}
