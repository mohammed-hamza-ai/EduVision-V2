import {
  StrictMode,
} from "react";

import {
  createRoot,
} from "react-dom/client";

import {
  GoogleOAuthProvider,
} from "@react-oauth/google";

import App from "./App";

import "./styles/global.css";

const GOOGLE_CLIENT_ID = (
  import.meta.env.VITE_GOOGLE_CLIENT_ID
);

console.log(
  "Google Client ID loaded:",
  GOOGLE_CLIENT_ID
);

createRoot(
  document.getElementById("root")!,
).render(
  <StrictMode>
    <GoogleOAuthProvider
      clientId={GOOGLE_CLIENT_ID}
    >
      <App />
    </GoogleOAuthProvider>
  </StrictMode>,
);