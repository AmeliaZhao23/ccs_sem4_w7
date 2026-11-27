"""AI Test Lab: local desktop starter. Edit only Steps 1-3."""

def choose_message(winner, confidence, threshold):
    # STEP 1: Convert the decimal model score to a percentage.
    score_percent = 0.0  # TODO 1: replace 0.0

    # Provided: show the exact units used by our comparison.
    details = (f"Model score: {score_percent:.2f}%"
               f" | Minimum score: {threshold:.0f}%")

    # STEP 2: Decide when the app should ask for help.
    if False:  # TODO 2: replace False
        # STEP 3: Use a cautious message instead of a guess.
        decision = "TODO 3: write a cautious message."
    else:
        decision = f"My guess: {winner}"

    # Provided: return the decision and details to the interface.
    return f"{decision}\n{details}"


def recognise(image, threshold=80):
    # Provided: last lesson's working model-calling code.
    if image is None:
        return "Choose a picture first.", {}
    import math
    try:
        threshold = float(threshold)
        if not math.isfinite(threshold) or not 0 <= threshold <= 100:
            raise ValueError("Minimum score must be between 0 and 100.")
    except (TypeError, ValueError):
        return "Minimum score must be between 0 and 100.", {}

    from shared.digit_model import predict
    try:
        scores = predict(image)
    except ValueError as error:
        return str(error), {}
    winner = max(scores, key=scores.get)
    confidence = scores[winner]
    message = choose_message(winner, confidence, threshold)
    return message, scores


# Provided: local browser interface, no remote server or API key.
if __name__ == "__main__":
    from shared.lab_ui import launch_desktop
    launch_desktop(recognise)
