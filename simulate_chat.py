from agent import generate_agent_reply, reset_session


def main() -> None:
    print("=== WhatsApp E-Commerce Agent Terminal Simulator ===")
    phone = input("Enter customer phone/ID (default: 201000000001): ").strip() or "201000000001"
    print(f"Active session for: {phone}")
    print("Type 'exit' to quit, or 'reset' to clear chat memory.\n")

    while True:
        try:
            user_msg = input(f"[{phone}] You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nExiting simulator.")
            break

        if not user_msg:
            continue
        if user_msg.lower() == "exit":
            print("Goodbye!")
            break
        if user_msg.lower() == "reset":
            reset_session(phone)
            print("Session reset.\n")
            continue

        try:
            reply = generate_agent_reply(phone, user_msg)
            print(f"\nAgent: {reply}\n")
        except Exception as exc:
            print(f"\n[Error]: {exc}\n")


if __name__ == "__main__":
    main()