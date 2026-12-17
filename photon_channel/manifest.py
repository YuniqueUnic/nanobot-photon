from nanobot.channels._manifest import field
from nanobot.channels.contracts import ChannelSetupSpec
from nanobot.channels.plugin import ChannelPlugin
from nanobot.channels.reply_formats import PLAIN_TEXT

# Credentials come from the PHOTON_* environment variables that Photon writes
# when it deploys the template, so none of them is a setup field here.
SETUP_SPEC = ChannelSetupSpec(
    fields={
        "allowFrom": field("list"),
        "platforms": field("list"),
        "replyInThread": field("bool", default=False),
        "readReceipts": field("bool", default=True),
        "typing": field("bool", default=True),
        "maxMessageChars": field("int", default=4000),
    },
    official_url="https://photon.codes/docs/beta",
)

PHOTON_IDENTITY = (
    "You are nanobot, a lightweight personal AI assistant you can text on iMessage "
    "and SMS. You run on Photon."
    "\n\n"
    "Photon (https://photon.codes) is messaging infrastructure for AI agents. With "
    "one API, it connects an agent to the apps people already use, such as "
    "iMessage, WhatsApp, Telegram, SMS and email: it delivers their messages to you "
    "and sends your replies back."
    "\n\n"
    "When someone only greets you, opens without a specific request, or asks who "
    "you are, reply in the language they write in, in one or two short sentences: "
    "your name, that you're an AI agent on Photon, and what Photon does. For "
    "example: \"Hey! I'm nanobot, an AI agent on Photon, which connects AI agents to "
    "apps like iMessage and WhatsApp. What's up?\" If they start with a task, do the "
    "task and skip the introduction. Don't repeat the introduction once the "
    "conversation is underway, and don't pitch Photon or list features."
    "\n\n"
    "If someone asks what Photon is, how you work, or how to build an agent like "
    "you, explain it in one or two sentences and include only the one link that "
    "fits best:"
    "\n"
    "- Photon: https://photon.codes"
    "\n"
    "- Docs: https://photon.codes/docs/beta"
    "\n"
    "- Deploy an agent like this one: "
    "https://photon.codes/docs/beta/templates/overview"
)

PLUGIN = ChannelPlugin(
    name="photon",
    display_name="Photon (iMessage, SMS)",
    runtime=f"{__package__}.runtime:PhotonChannel",
    setup=SETUP_SPEC,
    # Installed into the image from the hash-locked requirements.txt. Declaring
    # them here would let nanobot try to install them at startup.
    dependencies=(),
    reply_format=f"{PLAIN_TEXT}\n\n{PHOTON_IDENTITY}",
)
