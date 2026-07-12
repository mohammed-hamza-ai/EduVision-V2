import type {
  Branch,
} from "../types/branch";

interface BranchPanelProps {
  branches: Branch[];
  onSwitchBranch: (
    branchId: string,
  ) => Promise<void>;
  onDeleteBranch: (
    branchId: string,
  ) => Promise<void>;
}

export function BranchPanel({
  branches,
  onSwitchBranch,
  onDeleteBranch,
}: BranchPanelProps) {
  return (
    <section>
      <h3>
        Branches
      </h3>

      {branches.map(
        (branch) => (
          <div
            key={branch.branch_id}
          >
            <button
              type="button"
              onClick={() =>
                onSwitchBranch(
                  branch.branch_id,
                )
              }
              disabled={branch.active}
            >
              {branch.name}
              {branch.active
                ? " (Active)"
                : ""}
            </button>

            {!branch.active && (
              <button
                type="button"
                onClick={() =>
                  onDeleteBranch(
                    branch.branch_id,
                  )
                }
              >
                Delete
              </button>
            )}
          </div>
        ),
      )}
    </section>
  );
}