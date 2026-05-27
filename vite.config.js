import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
export default defineConfig({
    plugins: [react()],
    server: {
        port: 5173,
        open: true,
        // Proxy the NYX agent API in dev — it doesn't send CORS headers, so the
        // browser can't call it cross-origin. The proxy makes it same-origin.
        proxy: {
            "/agents": {
                target: "https://dev-api.nyx.today",
                changeOrigin: true,
                proxyTimeout: 120000,
                timeout: 120000,
            },
        },
    },
});
