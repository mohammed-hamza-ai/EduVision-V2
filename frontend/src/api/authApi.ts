import type {
  GoogleLoginRequest,
  TokenResponse,
} from "../types/auth";

import { API_BASE_URL } from "../config";

export async function loginWithGoogle(
  idToken: string,
): Promise<TokenResponse> {
  const request: GoogleLoginRequest = {
    id_token: idToken,
  };

  const response = await fetch(
    `${API_BASE_URL}/auth/google`,
    {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(
        request,
      ),
    },
  );

  if (!response.ok) {
    throw new Error(
      "Google authentication failed.",
    );
  }

  return response.json();
}