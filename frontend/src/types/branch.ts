export interface ForkBranchRequest {
  parent_branch_id: string;
  fork_message_id: string;
  name?: string;
}

export interface ForkBranchResponse {
  branch_id: string;
  parent_branch_id: string | null;
  name: string;
}

export interface SwitchBranchRequest {
  branch_id: string;
}

export interface SwitchBranchResponse {
  active_branch_id: string;
  name: string;
}

export interface Branch {
  branch_id: string;
  parent_branch_id: string | null;
  fork_message_id: string | null;
  head_message_id: string | null;
  name: string;
  active: boolean;
}

export interface BranchListResponse {
  branches: Branch[];
}