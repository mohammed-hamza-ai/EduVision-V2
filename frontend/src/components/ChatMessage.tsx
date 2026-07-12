interface ChatMessageProps {
  role: "user" | "assistant";
  content: string;
  model?: string;
  messageId?: string;

  onFork?: (
    messageId: string,
  ) => Promise<void>;

  onRetrievePdfImages?: (
    messageId: string,
  ) => Promise<void>;

  onRetrieveWebImages?: (
    messageId: string,
  ) => Promise<void>;

  onRetrieveAnimations?: (
    messageId: string,
  ) => Promise<void>;
}


export function ChatMessage({
  role,
  content,
  model,
  messageId,
  onFork,
  onRetrievePdfImages,
  onRetrieveWebImages,
  onRetrieveAnimations,
}: ChatMessageProps) {
  return (
    <article
      data-role={role}
    >
      <strong>
        {role === "user"
          ? "You"
          : "EduVision"}
      </strong>

      <p>
        {content}
      </p>

      {role === "assistant"
        && model && (
          <small>
            {model}
          </small>
        )}

      {role === "assistant"
        && messageId && (
          <div>
            {onFork && (
              <button
                type="button"
                onClick={() =>
                  onFork(
                    messageId,
                  )
                }
              >
                Branch
              </button>
            )}

            {onRetrievePdfImages && (
              <button
                type="button"
                onClick={() =>
                  onRetrievePdfImages(
                    messageId,
                  )
                }
              >
                PDF Images
              </button>
            )}

            {onRetrieveWebImages && (
              <button
                type="button"
                onClick={() =>
                  onRetrieveWebImages(
                    messageId,
                  )
                }
              >
                Web Images
              </button>
            )}

            {onRetrieveAnimations && (
              <button
                type="button"
                onClick={() =>
                  onRetrieveAnimations(
                    messageId,
                  )
                }
              >
                Animations
              </button>
            )}
          </div>
        )}
    </article>
  );
}


