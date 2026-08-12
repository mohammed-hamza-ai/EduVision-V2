import type {
  Conversation,
  ConversationSummary,
  CreateConversationRequest,
} from "../types/conversation";

const API_BASE_URL = (
  "https://cuddly-umbrella-q75q9jx674vjcx777-8001.app.github.dev"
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

export async function createConversation(
  request: CreateConversationRequest,
): Promise<Conversation> {
  const response = await fetch(
    `${API_BASE_URL}/conversation`,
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
      "Failed to create conversation.",
    );
  }

  return response.json();
}

export async function getConversations(): Promise<
  ConversationSummary[]
> {
  const response = await fetch(
    `${API_BASE_URL}/conversations`,
    {
      headers: getAuthHeaders(),
    },
  );

  if (!response.ok) {
    throw new Error(
      "Failed to retrieve conversations.",
    );
  }

  return response.json();
}

export async function getConversation(
  conversationId: string,
): Promise<Conversation> {
  const response = await fetch(
    `${API_BASE_URL}/conversation/${conversationId}`,
    {
      headers: getAuthHeaders(),
    },
  );

  if (!response.ok) {
    throw new Error(
      "Failed to retrieve conversation.",
    );
  }

  return response.json();
}

export async function deleteConversation(
  conversationId: string,
): Promise<void> {
  const response = await fetch(
    `${API_BASE_URL}/conversation/${conversationId}`,
    {
      method: "DELETE",
      headers: getAuthHeaders(),
    },
  );

  if (!response.ok) {
    throw new Error(
      "Failed to delete conversation.",
    );
  }
}