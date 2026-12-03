import type {
  ChatRequest,
  ChatResponse,
} from "../types/chat";

import { API_BASE_URL } from "../config";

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