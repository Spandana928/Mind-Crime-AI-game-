/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ["./src/**/*.{html,ts}"],
  theme: {
    extend: {
      colors: {
        noir: {
          bg: "#080B12",
          surface: "#10151F",
          card: "#171D29",
          border: "#293241",
          crimson: "#DC2626",
          gold: "#D4AF37",
          success: "#22C55E",
          warn: "#F59E0B",
          info: "#38BDF8",
          text: "#F8FAFC",
          muted: "#94A3B8",
        },
      },
      fontFamily: {
        display: ['"Cinzel"', '"Playfair Display"', "Georgia", "serif"],
        sans: ['"Inter"', "system-ui", "sans-serif"],
        doc: ['"IBM Plex Mono"', "ui-monospace", "monospace"],
        meta: ['"JetBrains Mono"', "ui-monospace", "monospace"],
      },
    },
  },
  plugins: [],
};
