import {
  useEffect,
  useState,
} from "react";

import {
  associateDocuments,
  deleteDocument,
  getDocuments,
  uploadDocument,
} from "../api/knowledgeApi";

import type {
  DocumentSummary,
} from "../types/knowledge";


interface SourcePanelProps {
  conversationId: string;
}


export function SourcePanel({
  conversationId,
}: SourcePanelProps) {
  const [
    documents,
    setDocuments,
  ] = useState<DocumentSummary[]>([]);

  const [
    selectedDocumentIds,
    setSelectedDocumentIds,
  ] = useState<string[]>([]);

  const [
    isUploading,
    setIsUploading,
  ] = useState(false);


  async function loadDocuments() {
    const response = await getDocuments();

    setDocuments(
      response,
    );
  }


  useEffect(() => {
    getDocuments()
      .then((response) => {
        setDocuments(
          response,
        );
      })
      .catch((error) => {
        console.error(
          "Failed to load documents.",
          error,
        );
      });
  }, []);


  async function handleUpload(
    event: React.ChangeEvent<HTMLInputElement>,
  ) {
    const file = event.target.files?.[0];

    if (!file) {
      return;
    }

    setIsUploading(
      true,
    );

    try {
      await uploadDocument(
        file,
      );

      await loadDocuments();
    } finally {
      setIsUploading(
        false,
      );

      event.target.value = "";
    }
  }


  function handleDocumentSelection(
    documentId: string,
  ) {
    setSelectedDocumentIds(
      (currentDocumentIds) => {
        if (
          currentDocumentIds.includes(
            documentId,
          )
        ) {
          return currentDocumentIds.filter(
            (currentDocumentId) =>
              currentDocumentId !== documentId,
          );
        }

        return [
          ...currentDocumentIds,
          documentId,
        ];
      },
    );
  }


  async function handleAssociateDocuments() {
    if (
      selectedDocumentIds.length === 0
    ) {
      return;
    }

    await associateDocuments(
      conversationId,
      {
        document_ids:
          selectedDocumentIds,
      },
    );
  }


  async function handleDeleteDocument(
    documentId: string,
  ) {
    await deleteDocument(
      documentId,
    );

    setSelectedDocumentIds(
      (currentDocumentIds) =>
        currentDocumentIds.filter(
          (currentDocumentId) =>
            currentDocumentId !== documentId,
        ),
    );

    await loadDocuments();
  }


  return (
    <aside>
      <h3>
        Knowledge Sources
      </h3>

      <label>
        Upload Document

        <input
          type="file"
          accept=".pdf"
          onChange={
            handleUpload
          }
          disabled={isUploading}
        />
      </label>

      {isUploading && (
        <p>
          Processing document...
        </p>
      )}

      <div>
        {documents.map(
          (document) => (
            <div
              key={
                document.document_id
              }
            >
              <label>
                <input
                  type="checkbox"
                  checked={
                    selectedDocumentIds.includes(
                      document.document_id,
                    )
                  }
                  onChange={() =>
                    handleDocumentSelection(
                      document.document_id,
                    )
                  }
                />

                {document.filename}
              </label>

              <small>
                {document.status}
              </small>

              <button
                type="button"
                onClick={() =>
                  handleDeleteDocument(
                    document.document_id,
                  )
                }
              >
                Delete
              </button>
            </div>
          ),
        )}
      </div>

      <button
        type="button"
        onClick={
          handleAssociateDocuments
        }
        disabled={
          selectedDocumentIds.length === 0
        }
      >
        Use Selected Sources
      </button>
    </aside>
  );
}