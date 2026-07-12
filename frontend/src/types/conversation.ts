export interface Conversation {
  conversation_id: string;
  active_branch_id: string;
  title: string;
  created_at: string;
  updated_at: string;
}

export interface ConversationSummary {
  conversation_id: string;
  title: string;
  active_branch_id: string;
  created_at: string;
  updated_at: string;
  branch_count: number;
}

export interface CreateConversationRequest {
  title?: string;
}