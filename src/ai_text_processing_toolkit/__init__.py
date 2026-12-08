from ai_text_processing_toolkit.text_service import (
    summarize_text,
    tell_facts,
    rewrite_text,
)


def main() -> None:
    text = "The morning mist clung tightly to the cobblestone streets as the small harbor town slowly began to wake. A lone fisherman untied his weathered wooden boat, watching the first golden rays of sunlight pierce the gray horizon. Nearby, the scent of freshly baked bread drifted out from the corner bakery, mingling with the salty ocean breeze. A stray ginger cat stretched lazily on a warm windowsill, observing the early commuters with half-closed eyes. Within an hour, the quiet stillness would vanish entirely, replaced by the lively chatter and bustle of the daily market."
    tone = "Soft"
    response = rewrite_text(text=text, tone=tone)
    print(response)


main()
