import type {
  DocumentAssociationRequest,
  DocumentAssociationResponse,
  DocumentDetail,
  DocumentSummary,
  UploadDocumentResponse,
  AnimationResponse,
  ImageRequest,
  RetrievedImage,
  WebImageResponse,
} from "../types/knowledge";

const API_BASE_URL = (
  "https://opulent-space-system-q75q9jx67xvwc9qqr-8000.app.github.dev"
);

const TOKEN_KEY = "eduvision_token";

function getAuthHeaders() {
  const token = localStorage.getItem(
    TOKEN_KEY,
  );

  return {
    Authorization: `Bearer ${token}`,
  };
}

export async function uploadDocument(
  file: File,
): Promise<UploadDocumentResponse> {
  const formData = new FormData();

  formData.append(
    "file",
    file,
  );

  const response = await fetch(
    `${API_BASE_URL}/knowledge/upload`,
    {
      method: "POST",
      headers: getAuthHeaders(),
      body: formData,
    },
  );

  if (!response.ok) {
    throw new Error(
      "Failed to upload document.",
    );
  }

  return response.json();
}

export async function getDocuments(): Promise<
  DocumentSummary[]
> {
  const response = await fetch(
    `${API_BASE_URL}/knowledge/documents`,
    {
      headers: getAuthHeaders(),
    },
  );

  if (!response.ok) {
    throw new Error(
      "Failed to retrieve documents.",
    );
  }

  return response.json();
}

export async function getDocument(
  documentId: string,
): Promise<DocumentDetail> {
  const response = await fetch(
    `${API_BASE_URL}/knowledge/documents/${documentId}`,
    {
      headers: getAuthHeaders(),
    },
  );

  if (!response.ok) {
    throw new Error(
      "Failed to retrieve document.",
    );
  }

  return response.json();
}

export async function deleteDocument(
  documentId: string,
): Promise<void> {
  const response = await fetch(
    `${API_BASE_URL}/knowledge/documents/${documentId}`,
    {
      method: "DELETE",
      headers: getAuthHeaders(),
    },
  );

  if (!response.ok) {
    throw new Error(
      "Failed to delete document.",
    );
  }
}

export async function associateDocuments(
  conversationId: string,
  request: DocumentAssociationRequest,
): Promise<DocumentAssociationResponse> {
  const response = await fetch(
    `${API_BASE_URL}/conversation/${conversationId}/documents`,
    {
      method: "POST",
      headers: {
        ...getAuthHeaders(),
        "Content-Type": "application/json",
      },
      body: JSON.stringify(
        request,
      ),
    },
  );

  if (!response.ok) {
    throw new Error(
      "Failed to associate documents.",
    );
  }

  return response.json();
}


export async function retrievePdfImages(
  request: ImageRequest,
): Promise<RetrievedImage[]> {
  const response = await fetch(
    `${API_BASE_URL}/knowledge/images/pdf`,
    {
      method: "POST",
      headers: {
        ...getAuthHeaders(),
        "Content-Type": "application/json",
      },
      body: JSON.stringify(
        request,
      ),
    },
  );

  if (!response.ok) {
    throw new Error(
      "Failed to retrieve PDF images.",
    );
  }

  return response.json();
}


export async function retrieveWebImages(
  request: ImageRequest,
): Promise<WebImageResponse> {
  const response = await fetch(
    `${API_BASE_URL}/knowledge/images/web`,
    {
      method: "POST",
      headers: {
        ...getAuthHeaders(),
        "Content-Type": "application/json",
      },
      body: JSON.stringify(
        request,
      ),
    },
  );

  if (!response.ok) {
    throw new Error(
      "Failed to retrieve web images.",
    );
  }

  return response.json();
}


export async function retrieveAnimations(
  request: ImageRequest,
): Promise<AnimationResponse> {
  const response = await fetch(
    `${API_BASE_URL}/knowledge/animations`,
    {
      method: "POST",
      headers: {
        ...getAuthHeaders(),
        "Content-Type": "application/json",
      },
      body: JSON.stringify(
        request,
      ),
    },
  );

  if (!response.ok) {
    throw new Error(
      "Failed to retrieve animations.",
    );
  }

  return response.json();
}