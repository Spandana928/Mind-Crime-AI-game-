/**
 * Production environment configuration.
 *
 * IMPORTANT:
 * - Do NOT put localhost, local Wi-Fi IPs, Ngrok, or Cloudflare Tunnel URLs here.
 * - Do NOT invent a deployed backend URL before deploying Render.
 * - After deploying FastAPI on Render Free, set `apiUrl` to:
 *     https://<your-render-service-name>.onrender.com/api/v1
 *   (or pass PROD_API_URL in the GitHub Actions workflow / Settings override).
 */
export const environment = {
  production: true,
  apiUrl: '',
  appName: 'MindCrime AI',
};
