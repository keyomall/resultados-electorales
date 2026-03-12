/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        pt: {
          red: '#D92027',
          gold: '#F4C430',
        }
      }
    },
  },
  plugins: [],
}
