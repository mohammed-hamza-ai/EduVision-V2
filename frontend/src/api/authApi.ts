import type {
  GoogleLoginRequest,
  TokenResponse,
} from "../types/auth";

const API_BASE_URL = (
  "https://cuddly-umbrella-q75q9jx674vjcx777-8001.app.github.dev"
);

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