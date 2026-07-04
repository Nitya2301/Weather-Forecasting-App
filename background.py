import base64
import os


def set_background(image_path):
    """
    Set the Streamlit app background using a local image.
    """

    if not os.path.exists(image_path):
        print(f"Background image not found: {image_path}")
        return ""

    with open(image_path, "rb") as img:
        encoded = base64.b64encode(img.read()).decode()

    return f"""
    <style>

    .stApp {{
        background:
            linear-gradient(
                rgba(0, 0, 0, 0.35),
                rgba(0, 0, 0, 0.35)
            ),
            url("data:image/jpeg;base64,{encoded}");

        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }}

    </style>
    """


def get_background(description):
    """
    Returns the background image according to weather.
    """

    description = description.lower()

    if "clear" in description:
        return "assets/backgrounds/sunny.jpg"

    elif "cloud" in description:
        return "assets/backgrounds/clouds.jpg"

    elif "rain" in description or "drizzle" in description:
        return "assets/backgrounds/rain.jpg"

    elif "thunder" in description:
        return "assets/backgrounds/thunder.jpg"

    elif "snow" in description:
        return "assets/backgrounds/snow.jpg"

    elif "mist" in description or "fog" in description or "haze" in description:
        return "assets/backgrounds/clouds.jpg"

    else:
        return "assets/backgrounds/clouds.jpg"