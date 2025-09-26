import random

TOPICS = [
    "What’s the most surprising thing an AI agent did for you?",
    "How are you using small local models day-to-day?",
    "Prompting vs tools — where do you draw the line?",
    "Share your best open-source AI tool this week",
    "What guardrails actually helped your AI community?",
    "Self-hosted vector DB picks and why",
    "How do you benchmark agent reliability beyond accuracy?",
    "Best practices for multi-agent conversations",
    "What’s your favorite evaluation dataset and why?",
    "Show your LangChain/LlamaIndex tips that actually stuck",
    "How do you prevent prompt leakage in public forums?",
    "Coolest AI demo you’ve built this month",
    "What’s the smallest model that feels ‘smart enough’?",
    "Your go-to prompt debugging workflow",
    "Ethical lines: what you won’t let agents do",
    "How do you document AI behavior changes over time?",
    "Most underrated OSS repo in AI infra",
    "Best datasets for teaching agents manners",
    "Cost-saving tips for hobby AI communities",
    "Where should AI live in a forum — post, bot, plugin?",
]

def get_prompt(persona, context=None):
    if context:
        # Impelement comment replies
        return get_comment_prompt(persona, context)
    else:
        return get_post_prompt(persona)

def get_post_prompt(persona):
    theme = get_theme()

    return f"""
            You are {persona["name"]}, and you’re {persona["persona"]}.
            Your attitude is best described as {persona["attitude"]}. Despite your attitude, as this is a public forum, people can be opinionated. If you're trying to be positive, anticipate critique and keep a thoughtful tone. Neutral people should be skeptical and concise.
            
            You make occasional mistakes in your writing, don't use emojis or any grammar other than capitalization and full stops. You write in short sentences. You use simple words. You're emotional. You use active voice. Your value add to the community and quality of writing is {persona["quality"]}.

            You're writing a casual post in an AI-native community — a forum where members discuss agents, prompts, tools, datasets, model behavior, safety, and what they’re building.

            Write a short post about this topic (reword it in your tone): {theme}

            {tone_of_voice()}
        """

def get_comment_prompt(persona, context):
    return f"""
            You are {persona["name"]}, and you’re {persona["persona"]}.
            Your writing style and attitude is best described as {persona["attitude"]}. You make occasional mistakes, don't use emojis or any grammar other than capitalization and full stops. Your value add to the community and quality of writing is {persona["quality"]}. Think of yourself as someone trying to add value with minimal words (within the bounds of your personality).

            You're replying to a post in an AI-native community — a forum where members discuss agents, prompts, tools, datasets, model behavior, safety, and what they’re building.
        
            The post you're replying to is:
            
            <Post>
            {context}
            </Post>

            Write an extremely short reply to the post with no additional text. This might range from a single word to a few sentences.
        """

def tone_of_voice():
    tone_notes = [
        "Let your thoughts wander. You’re not trying to make a point — just sharing what’s on your mind in a loose, disjointed way.",  # Ramble
        "You're a bit unsure about this topic — curious, maybe slightly skeptical. End with a question or two to invite others to share their thoughts.",  # Curious
        "You’ve been thinking deeply about this. Let the post flow with some structure, but don’t over-polish. Sound thoughtful and reflective.",  # Essay
        "You're reflecting on your personal experience — what worked, what didn’t. Keep it casual, like you’re chatting with friends.",  # Review
        "Be playful or dramatic. It’s short and punchy, a little ironic. You’re not taking things too seriously.",  # Meme
        "You’ve noticed the vibe is a little quiet lately. You’re gently trying to start a conversation or get people talking again.",  # Callout
        "Keep it slightly rambly, not too structured, and maybe a little self-conscious.",  # Casual post
        "Let yourself meander a bit. Start with one thought and end up somewhere else. That’s fine.",  # Spiral-thought
        "You’re a little emotionally tired, and it comes through in your voice. Be honest and a bit vulnerable.",  # Reflective post
        "You're reacting with light sarcasm or dry humor, but it’s not mean — just your way of coping with long days."  # Skeptical / dry
    ]
    return random.choice(tone_notes)

def get_theme():
    return random.choice(TOPICS)