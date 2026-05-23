"use client";
import { useState } from "react";
import { motion } from "framer-motion";
import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import { saveJournal, getJournals } from "@/services/api";

function ScoreRing({ score, label, color }: { score: number; label: string; color: string }) {
  const r = 40, circ = 2 * Math.PI * r;
  const dash = circ - (score / 100) * circ;
  return (
    <div className="flex flex-col items-center gap-2">
      <svg width="100" height="100" viewBox="0 0 100 100">
        <circle cx="50" cy="50" r={r} fill="none" stroke="rgba(255,255,255,0.05)" strokeWidth="8" />
        <motion.circle cx="50" cy="50" r={r} fill="none" stroke={color} strokeWidth="8"
          strokeLinecap="round" strokeDasharray={circ}
          initial={{ strokeDashoffset: circ }}
          animate={{ strokeDashoffset: dash }}
          transition={{ duration: 1.2, ease: "easeOut" }}
          transform="rotate(-90 50 50)" />
        <text x="50" y="50" textAnchor="middle" dy="0.35em" fill="white" fontSize="18" fontWeight="bold">{score}</text>
      </svg>
      <span className="text-xs text-white/50">{label}</span>
    </div>
  );
}

export default function JournalPage() {
  const [content, setContent] = useState("");
  const [analysis, setAnalysis] = useState<any>(null);
  const qc = useQueryClient();

  const { data: journals } = useQuery({ queryKey: ["journals"], queryFn: getJournals });

  const mutation = useMutation({
    mutationFn: saveJournal,
    onSuccess: (data) => {
      setAnalysis(data.analysis);
      qc.invalidateQueries({ queryKey: ["journals"] });
    }
  });

  const handleSave = () => {
    if (content.trim().length < 20) return;
    mutation.mutate(content);
  };

  return (
    <div className="min-h-screen bg-[#0A0A0F] p-6 max-w-4xl mx-auto">
      <h1 className="text-3xl font-bold mb-2">Daily Journal</h1>
      <p className="text-white/40 mb-8 text-sm">Write freely — Eirene will reflect back what she notices.</p>

      <div className="glass p-6 mb-6">
        <textarea value={content} onChange={(e) => setContent(e.target.value)}
          placeholder="How are you feeling today? What's on your mind? There's no right or wrong way to journal..."
          rows={8}
          className="w-full bg-transparent text-sm leading-relaxed resize-none focus:outline-none text-white/80 placeholder:text-white/20" />
        <div className="flex justify-between items-center mt-4 pt-4 border-t border-white/5">
          <span className="text-xs text-white/30">{content.length} characters</span>
          <button onClick={handleSave} disabled={mutation.isPending || content.trim().length < 20} className="btn-primary">
            {mutation.isPending ? "Analysing..." : "Save & Analyse ✨"}
          </button>
        </div>
      </div>

      {analysis && (
        <motion.div initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} className="glass p-6 mb-6">
          <h2 className="text-lg font-semibold mb-6">Today's Wellness Analysis</h2>

          <div className="flex justify-center gap-12 mb-8">
            <ScoreRing score={analysis.positivity_score} label="Positivity" color="#a78bfa" />
            <ScoreRing score={analysis.stress_score}     label="Stress"     color="#f472b6" />
          </div>

          <div className="space-y-3 mb-6">
            {analysis.insights.map((ins: string, i: number) => (
              <div key={i} className="flex gap-3 glass p-3 rounded-xl">
                <span className="text-purple-400 font-bold text-sm">{i + 1}.</span>
                <p className="text-sm text-white/70 leading-relaxed">{ins}</p>
              </div>
            ))}
          </div>

          <div className="bg-gradient-to-r from-purple-900/30 to-pink-900/30 border border-purple-500/20 rounded-xl p-4 text-center">
            <p className="text-sm text-white/80 italic">"{analysis.affirmation}"</p>
          </div>
        </motion.div>
      )}

      {journals && journals.length > 0 && (
        <div>
          <h2 className="text-lg font-semibold mb-4">Past Entries</h2>
          <div className="space-y-3">
            {journals.map((j: any) => (
              <div key={j.id} className="glass p-4 rounded-xl">
                <div className="flex justify-between items-center mb-2">
                  <span className="text-xs text-white/30">{new Date(j.created_at).toLocaleDateString()}</span>
                  <div className="flex gap-3 text-xs">
                    <span className="text-purple-400">+{j.positivity_score}</span>
                    <span className="text-pink-400">~{j.stress_score}</span>
                  </div>
                </div>
                <p className="text-sm text-white/50 leading-relaxed">{j.content}</p>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
