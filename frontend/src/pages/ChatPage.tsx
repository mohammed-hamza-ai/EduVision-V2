import {
  useEffect,
  useState,
} from "react";

import {
  createConversation,
  deleteConversation,
  getConversations,
} from "../api/conversationApi";

import {
  sendMessage,
} from "../api/chatApi";

import {
  deleteBranch,
  forkBranch,
  getBranches,
  getBranchHistory,
  switchBranch,
} from "../api/branchApi";

import {
  retrieveAnimations,
  retrievePdfImages,
  retrieveWebImages,
} from "../api/knowledgeApi";

import {
  Sidebar,
} from "../components/Sidebar";

import {
  ChatMessage,
} from "../components/ChatMessage";

import {
  ChatInput,
} from "../components/ChatInput";

import {
  BranchPanel,
} from "../components/BranchPanel";

import {
  SourcePanel,
} from "../components/SourcePanel";

import {
  MediaPanel,
} from "../components/MediaPanel";

import type {
  ConversationSummary,
} from "../types/conversation";

import type {
  Branch,
} from "../types/branch";

import type {
  Message,
} from "../types/chat";

import type {
  Animation,
  RetrievedImage,
  WebImage,
} from "../types/knowledge";


export function ChatPage() {
  const [
    conversations,
    setConversations,
  ] = useState<ConversationSummary[]>([]);

  const [
    activeConversationId,
    setActiveConversationId,
  ] = useState<string | null>(null);

  const [
    messages,
    setMessages,
  ] = useState<Message[]>([]);

  const [
    branches,
    setBranches,
  ] = useState<Branch[]>([]);

  const [
    isSending,
    setIsSending,
  ] = useState(false);

  const [
    pdfImages,
    setPdfImages,
  ] = useState<RetrievedImage[]>([]);

  const [
    webImages,
    setWebImages,
  ] = useState<WebImage[]>([]);

  const [
    animations,
    setAnimations,
  ] = useState<Animation[]>([]);

  const [
    isMediaLoading,
    setIsMediaLoading,
  ] = useState(false);

  const [
    isSidebarOpen,
    setIsSidebarOpen,
  ] = useState(true);


  function clearMedia() {
    setPdfImages([]);
    setWebImages([]);
    setAnimations([]);
  }


  async function loadConversations() {
    const response = await getConversations();

    setConversations(
      response,
    );
  }


  async function loadBranches(
    conversationId: string,
  ): Promise<Branch[]> {
    const response = await getBranches(
      conversationId,
    );

    setBranches(
      response.branches,
    );

    return response.branches;
  }


  async function loadBranchHistory(
    conversationId: string,
    branchId: string,
  ) {
    const response = await getBranchHistory(
      conversationId,
      branchId,
    );

    setMessages(
      response.messages,
    );
  }


  useEffect(() => {
    getConversations()
      .then((response) => {
        setConversations(
          response,
        );
      })
      .catch((error) => {
        console.error(
          "Failed to load conversations.",
          error,
        );
      });
  }, []);


  async function handleCreateConversation() {
    const conversation = await createConversation(
      {},
    );

    await loadConversations();

    setActiveConversationId(
      conversation.conversation_id,
    );

    setMessages([]);

    clearMedia();

    await loadBranches(
      conversation.conversation_id,
    );
  }


  async function handleSelectConversation(
    conversationId: string,
  ) {
    setActiveConversationId(
      conversationId,
    );

    clearMedia();

    const loadedBranches = await loadBranches(
      conversationId,
    );

    const activeBranch = loadedBranches.find(
      (branch) => branch.active,
    );

    if (activeBranch) {
      await loadBranchHistory(
        conversationId,
        activeBranch.branch_id,
      );
    } else {
      setMessages([]);
    }
  }


  async function handleDeleteConversation(
    conversationId: string,
  ) {
    await deleteConversation(
      conversationId,
    );

    if (
      activeConversationId
      === conversationId
    ) {
      setActiveConversationId(
        null,
      );

      setMessages([]);
      setBranches([]);

      clearMedia();
    }

    await loadConversations();
  }


  async function handleSendMessage(
    message: string,
  ) {
    if (!activeConversationId) {
      return;
    }

    setIsSending(
      true,
    );

    try {
      await sendMessage(
        {
          conversation_id:
            activeConversationId,
          message,
        },
      );

      const loadedBranches = await loadBranches(
        activeConversationId,
      );

      const activeBranch = loadedBranches.find(
        (branch) => branch.active,
      );

      if (activeBranch) {
        await loadBranchHistory(
          activeConversationId,
          activeBranch.branch_id,
        );
      }
    } finally {
      setIsSending(
        false,
      );
    }
  }


  async function handleForkBranch(
    messageId: string,
  ) {
    if (!activeConversationId) {
      return;
    }

    const activeBranch = branches.find(
      (branch) => branch.active,
    );

    if (!activeBranch) {
      return;
    }

    await forkBranch(
      activeConversationId,
      {
        parent_branch_id:
          activeBranch.branch_id,
        fork_message_id: messageId,
      },
    );

    await loadBranches(
      activeConversationId,
    );

    await loadConversations();
  }


  async function handleSwitchBranch(
    branchId: string,
  ) {
    if (!activeConversationId) {
      return;
    }

    await switchBranch(
      activeConversationId,
      {
        branch_id: branchId,
      },
    );

    clearMedia();

    await loadBranches(
      activeConversationId,
    );

    await loadBranchHistory(
      activeConversationId,
      branchId,
    );

    await loadConversations();
  }


  async function handleDeleteBranch(
    branchId: string,
  ) {
    if (!activeConversationId) {
      return;
    }

    await deleteBranch(
      activeConversationId,
      branchId,
    );

    clearMedia();

    const loadedBranches = await loadBranches(
      activeConversationId,
    );

    const activeBranch = loadedBranches.find(
      (branch) => branch.active,
    );

    if (activeBranch) {
      await loadBranchHistory(
        activeConversationId,
        activeBranch.branch_id,
      );
    }

    await loadConversations();
  }


  async function handleRetrievePdfImages(
    messageId: string,
  ) {
    if (!activeConversationId) {
      return;
    }

    setIsMediaLoading(
      true,
    );

    try {
      clearMedia();

      const response = await retrievePdfImages(
        {
          conversation_id:
            activeConversationId,
          message_id: messageId,
        },
      );

      setPdfImages(
        response,
      );
    } finally {
      setIsMediaLoading(
        false,
      );
    }
  }


  async function handleRetrieveWebImages(
    messageId: string,
  ) {
    if (!activeConversationId) {
      return;
    }

    setIsMediaLoading(
      true,
    );

    try {
      clearMedia();

      const response = await retrieveWebImages(
        {
          conversation_id:
            activeConversationId,
          message_id: messageId,
        },
      );

      setWebImages(
        response.images,
      );
    } finally {
      setIsMediaLoading(
        false,
      );
    }
  }


  async function handleRetrieveAnimations(
    messageId: string,
  ) {
    if (!activeConversationId) {
      return;
    }

    setIsMediaLoading(
      true,
    );

    try {
      clearMedia();

      const response = await retrieveAnimations(
        {
          conversation_id:
            activeConversationId,
          message_id: messageId,
        },
      );

      setAnimations(
        response.animations,
      );
    } finally {
      setIsMediaLoading(
        false,
      );
    }
  }


  return (
    <main>
      {isSidebarOpen ? (
        <Sidebar
          conversations={conversations}
          activeConversationId={
            activeConversationId
          }
          onSelectConversation={
            handleSelectConversation
          }
          onCreateConversation={
            handleCreateConversation
          }
          onDeleteConversation={
            handleDeleteConversation
          }
          onClose={() =>
            setIsSidebarOpen(false)
          }
        />
      ) : (
        <button
          type="button"
          className="sidebar-toggle-floating"
          onClick={() =>
            setIsSidebarOpen(true)
          }
          aria-label="Open conversations"
        >
          ☰
        </button>
      )}

      <section>
        {activeConversationId ? (
          <>
            <BranchPanel
              branches={branches}
              onSwitchBranch={
                handleSwitchBranch
              }
              onDeleteBranch={
                handleDeleteBranch
              }
            />

            <SourcePanel
              conversationId={
                activeConversationId
              }
            />

            <div>
              {messages.map(
                (message) => {
                  if (
                    message.role !== "user"
                    && message.role !== "assistant"
                  ) {
                    return null;
                  }

                  return (
                    <ChatMessage
                      key={message.message_id}
                      role={message.role}
                      content={message.content}
                      messageId={
                        message.message_id
                      }
                      onFork={
                        handleForkBranch
                      }
                      onRetrievePdfImages={
                        handleRetrievePdfImages
                      }
                      onRetrieveWebImages={
                        handleRetrieveWebImages
                      }
                      onRetrieveAnimations={
                        handleRetrieveAnimations
                      }
                    />
                  );
                },
              )}

              {isSending && (
                <p>
                  EduVision is thinking...
                </p>
              )}
            </div>

            <MediaPanel
              pdfImages={pdfImages}
              webImages={webImages}
              animations={animations}
              isLoading={
                isMediaLoading
              }
            />

            <ChatInput
              onSendMessage={
                handleSendMessage
              }
              disabled={isSending}
            />
          </>
        ) : (
          <p>
            Create or select a conversation.
          </p>
        )}
      </section>
    </main>
  );
}