/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ["./app/**/*.{js,ts,jsx,tsx}", "./components/**/*.{js,ts,jsx,tsx}"],
  theme: {
    extend: {
      colors: {
        bg:      "#0A0A0F",
        surface: "rgba(255,255,255,0.04)",
        border:  "rgba(255,255,255,0.08)",
        purple:  { DEFAULT: "#7C3AED", light: "#A78BFA", glow: "#6D28D9" },
        pink:    { DEFAULT: "#EC4899", glow: "#DB2777" },
      },
      backdropBlur: { glass: "20px" },
      boxShadow: {
        glow:   "0 0 40px rgba(124,58,237,0.3)",
        "glow-sm": "0 0 20px rgba(124,58,237,0.2)",
      },
      animation: {
        "float": "float 6s ease-in-out infinite",
        "pulse-slow": "pulse 4s ease-in-out infinite",
        "spin-slow": "spin 20s linear infinite",
      },
      keyframes: {
        float: {
          "0%, 100%": { transform: "translateY(0px)" },
          "50%":      { transform: "translateY(-20px)" },
        },
      },
    },
  },
  plugins: [],
};
