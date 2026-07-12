import type {
  ChatRequest,
  ChatResponse,
} from "../types/chat";

const API_BASE_URL = (
  "https://opulent-space-system-q75q9jx67xvwc9qqr-8000.app.github.dev"
);

const TOKEN_KEY = "eduvision_token";

function getAuthHeaders() {
  const token = localStorage.getItem(
    TOKEN_KEY,
  );

  return {
    "Content-Type": "application/json",
    Authorization: `Bearer ${token}`,
  };
}

export async function sendMessage(
  request: ChatRequest,
): Promise<ChatResponse> {
  const response = await fetch(
    `${API_BASE_URL}/chat`,
    {
      method: "POST",
      headers: getAuthHeaders(),
      body: JSON.stringify(
        request,
      ),
    },
  );

  if (!response.ok) {
    throw new Error(
      "Failed to send message.",
    );
  }

  return response.json();
}