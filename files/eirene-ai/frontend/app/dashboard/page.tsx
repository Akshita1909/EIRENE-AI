"use client";
import { useQuery } from "@tanstack/react-query";
import { getDashboard } from "@/services/api";
import {
  LineChart, Line, XAxis, YAxis, Tooltip, ResponsiveContainer,
  PieChart, Pie, Cell, Legend
} from "recharts";

const EMOTION_COLORS: Record<string, string> = {
  happy: "#22c55e", sad: "#60a5fa", anxious: "#f59e0b",
  angry: "#ef4444", lonely: "#a78bfa", burnout: "#f97316", neutral: "#94a3b8",
};

export default function DashboardPage() {
  const { data, isLoading } = useQuery({ queryKey: ["dashboard"], queryFn: getDashboard });

  if (isLoading) return (
    <div className="min-h-screen bg-[#0A0A0F] flex items-center justify-center">
      <div className="text-white/40">Loading your wellness data...</div>
    </div>
  );

  return (
    <div className="min-h-screen bg-[#0A0A0F] p-6 max-w-6xl mx-auto">
      <h1 className="text-3xl font-bold mb-2">Wellness Dashboard</h1>
      <p className="text-white/40 mb-8 text-sm">Your emotional patterns over the last 7 days.</p>

      {/* Stats */}
      <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-8">
        {[
          { label: "Messages This Week", value: data?.total_messages ?? 0 },
          { label: "Dominant Emotion",   value: data?.dominant_emotion ?? "—" },
          { label: "Journal Entries",    value: "—" },
          { label: "Wellness Streak",    value: "—" },
        ].map((s) => (
          <div key={s.label} className="glass p-4 text-center">
            <div className="text-2xl font-bold text-purple-300 capitalize">{s.value}</div>
            <div className="text-xs text-white/40 mt-1">{s.label}</div>
          </div>
        ))}
      </div>

      {/* Line chart */}
      <div className="glass p-6 mb-6">
        <h2 className="text-lg font-semibold mb-4">7-Day Emotional Trend</h2>
        <ResponsiveContainer width="100%" height={250}>
          <LineChart data={data?.trend ?? []}>
            <XAxis dataKey="day" stroke="#ffffff30" tick={{ fill: "#ffffff50", fontSize: 12 }} />
            <YAxis stroke="#ffffff30" tick={{ fill: "#ffffff50", fontSize: 12 }} domain={[0, 100]} />
            <Tooltip contentStyle={{ background: "#1a1a2e", border: "1px solid rgba(255,255,255,0.1)", borderRadius: 8 }} />
            <Line type="monotone" dataKey="positivity" stroke="#a78bfa" strokeWidth={2} dot={false} name="Positivity" />
            <Line type="monotone" dataKey="stress"     stroke="#f472b6" strokeWidth={2} dot={false} name="Stress" />
          </LineChart>
        </ResponsiveContainer>
      </div>

      {/* Pie chart */}
      {data?.distribution?.length > 0 && (
        <div className="glass p-6">
          <h2 className="text-lg font-semibold mb-4">Emotion Distribution</h2>
          <ResponsiveContainer width="100%" height={250}>
            <PieChart>
              <Pie data={data.distribution} dataKey="value" nameKey="name" cx="50%" cy="50%" outerRadius={90}>
                {data.distribution.map((entry: any) => (
                  <Cell key={entry.name} fill={EMOTION_COLORS[entry.name] || "#94a3b8"} />
                ))}
              </Pie>
              <Legend />
              <Tooltip contentStyle={{ background: "#1a1a2e", border: "1px solid rgba(255,255,255,0.1)", borderRadius: 8 }} />
            </PieChart>
          </ResponsiveContainer>
        </div>
      )}
    </div>
  );
}
