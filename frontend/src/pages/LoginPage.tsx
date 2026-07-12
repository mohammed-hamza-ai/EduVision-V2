import {
  GoogleLogin,
} from "@react-oauth/google";

import {
  loginWithGoogle,
} from "../api/authApi";

import type {
  User,
} from "../types/auth";

interface LoginPageProps {
  onLogin: (
    accessToken: string,
    user: User,
  ) => void;
}

export function LoginPage({
  onLogin,
}: LoginPageProps) {
  async function handleGoogleLogin(
    credential: string,
  ) {
    try {
      const response = await loginWithGoogle(
        credential,
      );

      onLogin(
        response.access_token,
        response.user,
      );
    } catch (error) {
      console.error(
        "Authentication failed.",
        error,
      );
    }
  }

  return (
    <main>
      <h1>EduVision</h1>

      <p>
        Learn beyond the textbook.
      </p>

      <GoogleLogin
        onSuccess={(response) => {
          if (response.credential) {
            handleGoogleLogin(
              response.credential,
            );
          }
        }}
        onError={() => {
          console.error(
            "Google login failed.",
          );
        }}
      />
    </main>
  );
}