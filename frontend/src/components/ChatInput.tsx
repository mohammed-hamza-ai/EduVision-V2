import {
  useState,
} from "react";

interface ChatInputProps {
  onSendMessage: (
    message: string,
  ) => Promise<void>;
  disabled?: boolean;
}

export function ChatInput({
  onSendMessage,
  disabled = false,
}: ChatInputProps) {
  const [
    message,
    setMessage,
  ] = useState("");

  async function handleSubmit(
    event: React.FormEvent<HTMLFormElement>,
  ) {
    event.preventDefault();

    const trimmedMessage = (
      message.trim()
    );

    if (
      !trimmedMessage
      || disabled
    ) {
      return;
    }

    setMessage("");

    await onSendMessage(
      trimmedMessage,
    );
  }

  return (
    <form
      onSubmit={handleSubmit}
    >
      <input
        type="text"
        value={message}
        onChange={(event) =>
          setMessage(
            event.target.value,
          )
        }
        placeholder="Ask EduVision..."
        disabled={disabled}
      />

      <button
        type="submit"
        disabled={
          disabled
          || !message.trim()
        }
      >
        Send
      </button>
    </form>
  );
}