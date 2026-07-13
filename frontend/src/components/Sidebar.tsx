import type {
  ConversationSummary,
} from "../types/conversation";


interface SidebarProps {
  conversations: ConversationSummary[];
  activeConversationId: string | null;
  onSelectConversation: (
    conversationId: string,
  ) => void;
  onCreateConversation: () => void;
  onDeleteConversation: (
    conversationId: string,
  ) => void;
  onClose: () => void;
}


export function Sidebar({
  conversations,
  activeConversationId,
  onSelectConversation,
  onCreateConversation,
  onDeleteConversation,
  onClose,
}: SidebarProps) {
  return (
    <aside className="conversation-sidebar">
      <div className="sidebar-header">
        <h2>
          EduVision
        </h2>

        <button
          type="button"
          onClick={onClose}
          aria-label="Close conversations"
        >
          ×
        </button>
      </div>

      <button
        type="button"
        onClick={onCreateConversation}
      >
        New Chat
      </button>

      <nav>
        {conversations.map(
          (conversation) => (
            <div
              key={
                conversation.conversation_id
              }
            >
              <button
                type="button"
                onClick={() =>
                  onSelectConversation(
                    conversation.conversation_id,
                  )
                }
                disabled={
                  activeConversationId
                  === conversation.conversation_id
                }
              >
                {conversation.title}
              </button>

              <button
                type="button"
                onClick={() =>
                  onDeleteConversation(
                    conversation.conversation_id,
                  )
                }
              >
                Delete
              </button>
            </div>
          ),
        )}
      </nav>
    </aside>
  );
}