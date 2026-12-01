from neonize.client import NewClient
from neonize.events import ConnectedEv, MessageEv
from neonize.utils.jid import Jid2String

from agent import generate_agent_reply

SESSION_DB = "whatsapp_session.sqlite3"
client = NewClient(SESSION_DB)


@client.event(ConnectedEv)
def on_connected(_: NewClient, __: ConnectedEv):
    print("WhatsApp connected and ready!")


@client.event(MessageEv)
def on_message(cli: NewClient, event: MessageEv):
    msg = event.Message
    info = event.Info

    sender = info.MessageSource.Sender.User or Jid2String(info.MessageSource.Chat).split("@")[0]
    chat_server = info.MessageSource.Chat.Server
    is_me = info.MessageSource.IsFromMe
    is_group = info.MessageSource.IsGroup

    print(f"[RAW] from={sender} server={chat_server} me={is_me} grp={is_group}")

    if is_me or is_group:
        return
    if chat_server not in ("s.whatsapp.net", "lid"):
        return

    text = (
        msg.conversation
        or (msg.extendedTextMessage.text if msg.HasField("extendedTextMessage") else "")
        or ""
    ).strip()

    print(f"[Incoming] from={sender} text={text!r}")

    if not text:
        return

    try:
        reply = generate_agent_reply(sender, text)
        print(f"[Reply] to={sender}: {reply!r}")
        if reply:
            cli.send_message(info.MessageSource.Chat, reply)
    except Exception as exc:
        print(f"[Error handling message from {sender}]: {exc}")


if __name__ == "__main__":
    print("Starting WhatsApp bot...")
    client.connect()