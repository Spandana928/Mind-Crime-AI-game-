import type { CapacitorConfig } from '@capacitor/cli';

const config: CapacitorConfig = {
  appId: 'com.mindcrime.ai',
  appName: 'MindCrime AI',
  webDir: 'dist/mindcrime-ai/browser',
  backgroundColor: '#080B12',
  server: {
    androidScheme: 'https',
    // For local Android emulator testing ONLY, temporarily point environment.prod.ts apiUrl to:
    // http://10.0.2.2:8000/api/v1
    // For physical Android phones, set your deployed public HTTPS backend URL in environment.prod.ts.
  },
  android: {
    backgroundColor: '#080B12',
    allowMixedContent: false,
  },
};

export default config;
