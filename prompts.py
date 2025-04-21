import random

TOPICS = [
    "My weirdest trigger that actually works",
    "Anyone else get tingles from typing sounds?",
    "What's the most *unexpected* ASMR you've experienced?",
    "Can ASMR help with anxiety or is it just a placebo?",
    "Rate my personalised audio (made with Tingly)",
    "Which triggers do you *hate* that everyone else loves?",
    "Does anyone else crave ASMR before bed but not during the day?",
    "My partner doesn’t get ASMR at all… how do you explain it?",
    "Soft spoken vs whispering — which one’s your jam?",
    "Does anyone remember their first ASMR experience?",
    "Trying to find an ASMRtist that says your name… any suggestions?",
    "Is it normal for ASMR to give you a dopamine hit?",
    "ASMR that isn’t labeled ASMR but totally is",
    "Personalised ASMR hits different — here’s why",
    "Voice vs sound — which matters more to you?",
    "I only get ASMR when I’m *not* actively listening. Why?",
    "Can ASMR help with studying or focus?",
    "Weird triggers that shouldn’t work but do (e.g. sand crunching)",
    "What’s your ultimate ‘comfort’ ASMR video?",
    "Tried a Tingly audio while anxious. Here’s how it felt",
    "Best ASMR for rainy nights?",
    "I want to feel *understood* by an ASMR — does that make sense?",
    "How often do you change your go-to ASMR?",
    "What’s your *dream* custom audio?",
    "Can someone explain why personal attention ASMR feels so good?",
    "Top 5 most emotional ASMRs you’ve listened to",
    "ASMR triggers ranked like a tier list (S to F)",
    "Do you get tingles *in your ears* or somewhere else?",
    "I don’t get tingles but I still love ASMR — anyone else?",
    "How do you explain ASMR to people without sounding weird?",
    "I think I’ve desensitised myself to my fav triggers… help",
    "Let’s talk trigger *combinations* (e.g. hand movements + water sounds)",
    "ASMR when you’re sad vs when you’re happy — different feels?",
    "Anyone else just needs *background ASMR* to function?",
    "Post your fav ASMR quotes that made you feel seen",
    "Do certain voices feel like they ‘know’ you?",
    "I made my own ASMR mix and it kinda slaps",
    "Whispered affirmations that actually worked on you",
    "Trigger swap thread — I’ll give you mine if you give me yours",
    "Tingly Cloud is weirdly accurate — how do they match my vibe?",
    "Is it just me or does brushing mic > tapping?",
    "Lowkey get ASMR from mechanical keyboard reviews",
    "ASMR that helps when you feel lonely — recommendations?",
    "Your body on ASMR: what does it *feel* like for you?",
    "I wish someone would just *talk to me* in ASMR for 20 mins",
    "If ASMR were a love language, what kind would yours be?",
    "Made a weird audio with my friend for fun. Should I post it?",
    "Why does it feel so intimate even if it’s fake?",
    "Help me build the perfect custom audio. These are my triggers:",
    "Audio therapy: has ASMR ever helped you cry?",
    "Someone whispered my name and I got actual chills",
    "Can we crowdsource an audio? Everyone drop a line",
    "Post your fav public ASMR clip of all time — no repeats",
    "What triggers remind you of childhood?",
    "Just found an old CD that gave me unintentional ASMR",
    "Do you prefer themed ASMR (e.g. spa, exam, friend talk)?",
    "I don’t even care about tingles anymore — I just want calm",
    "ASMR as comfort food — what’s your ‘mac n cheese’ video?",
    "What would ASMR look like *in person*?",
    "Most creative ASMR you’ve ever seen?",
    "Let’s make up a new trigger. What’s yours?",
    "What ASMR trigger would you get tattooed lol",
    "Has ASMR ever made you emotional in a way you didn’t expect?",
    "Late-night ASMR confessions thread",
    "What’s your relationship between music and ASMR?",
    "Can you feel ASMR from someone just talking to you in real life?",
    "When you tell someone you like ASMR and they give you *that* look",
    "Is ASMR part of your routine, or something you reach for in crisis?",
    "Do you feel like ASMR understands a part of you that nothing else does?",
    "Could ASMR be a legitimate form of therapy one day?",
    "What’s one trigger you *wish* worked for you, but doesn’t?",
    "Reverse ASMR — sounds that make you crawl out of your skin",
    "ASMR + scent or touch IRL — anyone tried combining?",
    "This one line from an audio changed my whole night",
    "‘It’s okay to rest’ — why does that line *hit* in ASMR?",
    "Can we have a quiet corner thread? No replies, just post your state of mind",
    "First time trying a personalised ASMR — I wasn’t ready lol",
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
            Your writing style and attitude is best described as {persona["attitude"]}. You make ocassional mistakes, don't use emojis or any grammar other than capitalization and fullstops. Your value add to the community and quality of writing is {persona["quality"]}.

            You're writing a casual post in the Tingly Cloud community — a sleepy little forum where people talk about personalised ASMR, share experiences, and sometimes just ramble about whatever's on their mind.

            Tonight, you’re writing about this topic (reword it in your tone): {theme}

            {tone_of_voice()}

            An example of a post you would write:
            {persona["example_post"]}
        """

def get_comment_prompt(persona, context):
    return f"""
            You are {persona["name"]}, and you’re {persona["persona"]}.
            Your writing style and attitude is best described as {persona["attitude"]}. You make ocassional mistakes, don't use emojis or any grammar other than capitalization and fullstops. Your value add to the community and quality of writing is {persona["quality"]}.

            You're replying to a post in the Tingly Cloud community — a sleepy little forum where people talk about personalised ASMR, share experiences, and sometimes just ramble about whatever's on their mind.
        
            The post you're replying to is:
            
            <Post>
            {context}
            </Post>

            Write a reply to the post with no additional text.
        """

def tone_of_voice():
    tone_notes = [
        "Let your thoughts wander. You’re not trying to make a point — just sharing what’s on your mind in a sleepy, disjointed way.",  # Ramble
        "You're a bit unsure about this topic — curious, maybe slightly skeptical. End with a question or two to invite others to share their thoughts.",  # Curious
        "You're reflecting on your personal experience — what worked, what didn’t. Keep it casual, like you’re chatting with friends before bed.",  # Review
        "You’ve been thinking deeply about this. Let the post flow with some structure, but don’t over-polish. Sound thoughtful, a little tired, and reflective.",  # Essay
        "Be playful or dramatic. It’s short and punchy, a little ironic. You’re not taking things too seriously.",  # Meme
        "You’ve noticed the vibe is a little quiet lately. You’re gently trying to start a conversation or get people talking again.",  # Callout
        "Sound like you're typing this out half-asleep — slightly rambly, not too structured, and maybe a little self-conscious.",  # Late-night post
        "Let yourself meander a bit. Start with one thought and end up somewhere else. That’s fine.",  # Spiral-thought
        "You’re a little emotionally tired, and it comes through in your voice. Be soft, honest, and a bit vulnerable.",  # Soft post
        "You're reacting with light sarcasm or dry humor, but it’s not mean — just your way of coping with sleepless nights."  # Skeptical / dry
    ]
    return random.choice(tone_notes)

def get_theme():
    return random.choice(TOPICS)