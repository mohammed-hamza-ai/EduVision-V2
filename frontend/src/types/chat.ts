export interface ChatRequest {
  conversation_id: string;
  message: string;
}

export interface ChatResponse {
  response: string;
  model: string;
  message_id: string;
}

export interface Message {
  message_id: string;
  parent_message_id: string | null;
  branch_id: string;
  role: "user" | "assistant" | "tool" | "system";
  content: string;
  timestamp: string;
}

export interface BranchHistoryResponse {
  messages: Message[];
}