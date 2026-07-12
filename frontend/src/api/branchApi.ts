import type {
  BranchListResponse,
  ForkBranchRequest,
  ForkBranchResponse,
  SwitchBranchRequest,
  SwitchBranchResponse,
} from "../types/branch";

import type {
  BranchHistoryResponse,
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

export async function getBranches(
  conversationId: string,
): Promise<BranchListResponse> {
  const response = await fetch(
    `${API_BASE_URL}/conversation/${conversationId}/branches`,
    {
      headers: getAuthHeaders(),
    },
  );

  if (!response.ok) {
    throw new Error(
      "Failed to retrieve branches.",
    );
  }

  return response.json();
}

export async function forkBranch(
  conversationId: string,
  request: ForkBranchRequest,
): Promise<ForkBranchResponse> {
  const response = await fetch(
    `${API_BASE_URL}/conversation/${conversationId}/fork`,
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
      "Failed to fork branch.",
    );
  }

  return response.json();
}

export async function switchBranch(
  conversationId: string,
  request: SwitchBranchRequest,
): Promise<SwitchBranchResponse> {
  const response = await fetch(
    `${API_BASE_URL}/conversation/${conversationId}/switch`,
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
      "Failed to switch branch.",
    );
  }

  return response.json();
}

export async function deleteBranch(
  conversationId: string,
  branchId: string,
): Promise<void> {
  const response = await fetch(
    `${API_BASE_URL}/conversation/${conversationId}/branches/${branchId}`,
    {
      method: "DELETE",
      headers: getAuthHeaders(),
    },
  );

  if (!response.ok) {
    throw new Error(
      "Failed to delete branch.",
    );
  }
}

export async function getBranchHistory(
  conversationId: string,
  branchId: string,
): Promise<BranchHistoryResponse> {
  const response = await fetch(
    `${API_BASE_URL}/conversation/${conversationId}/branches/${branchId}/messages`,
    {
      headers: getAuthHeaders(),
    },
  );

  if (!response.ok) {
    throw new Error(
      "Failed to retrieve branch history.",
    );
  }

  return response.json();
}