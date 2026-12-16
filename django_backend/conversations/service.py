from conversations.models import Conversation
import uuid


def create_conversation(title="New Conversation"):

    thread_id = str(uuid.uuid4())

    conversation = Conversation.objects.create(
        thread_id=thread_id,
        title=title
    )

    return conversation