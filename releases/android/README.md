# MindCrime AI — Android APK Release Folder

The local signed debug APK has been built and verified:

- **File:** `MindCrime-AI.apk`
- **Path:** `D:\ANTIGRAVITYYYYYYY\MindCrime AI\releases\android\MindCrime-AI.apk`
- **Package ID:** `com.mindcrime.ai` (`versionCode 1`, `versionName 1.0`)
- **Android Support:** `minSdkVersion 24` (Android 7.0+) · `targetSdkVersion 36` (Android 16)
- **Size:** `11,435,008` bytes (`10.91 MB`)
- **SHA-256:** `F669537837FC278ADBDE5210DBC1801FA4942EE2EBA0C691CE9E92157CEB0AED`
- **Signature:** Verified with APK Signature Scheme v2 (`CN=Android Debug`, RSA 2048-bit)

## Install via USB Cable
1. Connect your Android phone to this Windows laptop via USB (choose **File Transfer / MTP** on the phone).
2. Copy `MindCrime-AI.apk` into your phone's **Download** folder.
3. On your phone, open **Files / File Manager → Downloads** and tap `MindCrime-AI.apk`.
4. If prompted, allow **Install unknown apps** for your file manager, then tap **Install**.

## Rebuild Locally
Toolchain is installed at `D:\android-toolchain\` (`JAVA_HOME`, `ANDROID_HOME`, `ANDROID_SDK_ROOT`, and `Path` are configured in User environment variables).

```powershell
$env:GRADLE_USER_HOME = 'D:\android-toolchain\gradle-home'
cd "d:\ANTIGRAVITYYYYYYY\MindCrime AI\frontend"
npm.cmd run build
npx.cmd cap sync android
cd android
.\gradlew.bat assembleDebug
Copy-Item "app\build\outputs\apk\debug\app-debug.apk" "..\..\releases\android\MindCrime-AI.apk" -Force
```

## Important Backend Connectivity Note
This APK bundles the full Angular UI and local illustrated assets (`assets/public/`). However, `frontend/src/environments/environment.prod.ts` currently sets `apiUrl: '/api/v1'`, which resolves to `https://localhost/api/v1` inside the phone's WebView and **will not** reach `http://127.0.0.1:8000` running on your laptop.

To enable live backend and AI features on a physical Android phone:
1. Deploy the FastAPI backend (`backend/`) to a public HTTPS host (free-tier options such as Render/Railway/Fly.io) with a production database (`DATABASE_URL`).
2. Set `AI_PROVIDER=gemini`, `GEMINI_API_KEY`, `GEMINI_CHAT_MODEL`, and `GEMINI_CASE_MODEL` on the backend host (currently running locally in `mock` mode with no `.env` file).
3. Update `apiUrl` in `frontend/src/environments/environment.prod.ts` to `https://<your-backend-domain>/api/v1` and rebuild/resync/re-run `assembleDebug`.
